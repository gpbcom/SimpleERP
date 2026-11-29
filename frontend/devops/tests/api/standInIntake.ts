import { createServer, type Server } from 'node:http'
import type { AddressInfo } from 'node:net'

/** One request the stand-in received, as the intake API would have seen it. */
export interface RecordedRequest {
  method: string
  url: string
  path: string
  query: URLSearchParams
  headers: Record<string, string | string[] | undefined>
  body: Buffer
}

/** One scripted answer: a JSON body with a status, or a dropped connection. */
export type ScriptedAnswer =
  | { kind: 'json'; status: number; body: unknown; problem?: boolean }
  | { kind: 'drop' }

/**
 * A real local HTTP server that answers like the intake API of the `devops` service.
 *
 * Answers are scripted per `METHOD path`: each request takes the next scripted answer, and the last one is repeated.
 * A path with no script answers 404. Every request is recorded, body included.
 */
export class StandInIntake {
  readonly requests: RecordedRequest[] = []
  readonly url: string
  private readonly scripts = new Map<string, ScriptedAnswer[]>()
  private readonly server: Server

  private constructor(server: Server, url: string) {
    this.server = server
    this.url = url
  }

  static async start(): Promise<StandInIntake> {
    const holder: { current?: StandInIntake } = {}
    const server = createServer((request, response) => {
      const chunks: Buffer[] = []
      request.on('data', (chunk: Buffer) => chunks.push(chunk))
      request.on('end', () => {
        const self = holder.current
        if (self === undefined) {
          response.writeHead(500).end()
          return
        }
        const parsed = new URL(request.url ?? '/', 'http://stand-in')
        self.requests.push({
          method: request.method ?? 'GET',
          url: request.url ?? '',
          path: parsed.pathname,
          query: parsed.searchParams,
          headers: request.headers,
          body: Buffer.concat(chunks),
        })
        const answer = self.next(`${request.method} ${parsed.pathname}`)
        if (answer === null) {
          response.writeHead(404, { 'content-type': 'application/problem+json' })
          response.end(JSON.stringify({ status: 404, code: 'DEVOPS-NOT-FOUND-01' }))
          return
        }
        if (answer.kind === 'drop') {
          request.socket.destroy()
          return
        }
        response.writeHead(answer.status, {
          'content-type': answer.problem ? 'application/problem+json' : 'application/json',
        })
        response.end(JSON.stringify(answer.body))
      })
    })
    await new Promise<void>((resolve) => server.listen(0, '127.0.0.1', resolve))
    const { port } = server.address() as AddressInfo
    const instance = new StandInIntake(server, `http://127.0.0.1:${port}`)
    holder.current = instance
    return instance
  }

  private next(key: string): ScriptedAnswer | null {
    const script = this.scripts.get(key)
    if (script === undefined || script.length === 0) {
      return null
    }
    return script.length > 1 ? (script.shift() as ScriptedAnswer) : script[0]
  }

  /** Script the answers of `METHOD path`, in order. */
  script(method: string, path: string, ...answers: ScriptedAnswer[]): void {
    this.scripts.set(`${method} ${path}`, [...answers])
  }

  /** Answer with a JSON body. */
  json(status: number, body: unknown): ScriptedAnswer {
    return { kind: 'json', status, body }
  }

  /** Answer with a problem+json body, as the problem handler of the service does. */
  problem(status: number, code: string): ScriptedAnswer {
    return {
      kind: 'json',
      status,
      problem: true,
      body: { type: 'about:blank', title: 'Refused', status, detail: 'Why.', code },
    }
  }

  /** Close the connection with no answer, like a network failure. */
  drop(): ScriptedAnswer {
    return { kind: 'drop' }
  }

  /** The requests received on `METHOD path`. */
  received(method: string, path: string): RecordedRequest[] {
    return this.requests.filter((item) => item.method === method && item.path === path)
  }

  async close(): Promise<void> {
    this.server.closeAllConnections()
    await new Promise<void>((resolve, reject) => {
      this.server.close((error) => (error ? reject(error) : resolve()))
    })
  }
}

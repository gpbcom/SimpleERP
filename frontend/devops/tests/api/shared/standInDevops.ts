import { createServer } from 'node:http'
import type { AddressInfo } from 'node:net'

/** One request the stand-in received, as the `devops` API would have seen it. */
export interface StandInRequest {
  method: string
  path: string
  query: URLSearchParams
  body: unknown
}

/** One answer of a handler: status 0 closes the connection with no answer, like a network failure. */
export interface StandInAnswer {
  status: number
  body?: unknown
  contentType?: string
}

export type StandInHandler = (request: StandInRequest) => StandInAnswer

/** A running stand-in: its address, every request it received, and how to stop it. */
export interface StandInDevops {
  url: string
  requests: StandInRequest[]
  close(): Promise<void>
}

/**
 * Start a real local HTTP server that answers like the `devops` service.
 *
 * The keys of `handlers` are `METHOD /path`. A path with no handler answers a 404 problem. A body is sent as JSON,
 * with the content type `application/json` unless the answer names another.
 */
export async function startStandInDevops(handlers: Record<string, StandInHandler>): Promise<StandInDevops> {
  const requests: StandInRequest[] = []
  const server = createServer((incoming, response) => {
    const chunks: Buffer[] = []
    incoming.on('data', (chunk: Buffer) => chunks.push(chunk))
    incoming.on('end', () => {
      const parsed = new URL(incoming.url ?? '/', 'http://stand-in')
      const raw = Buffer.concat(chunks).toString('utf-8')
      const request: StandInRequest = {
        method: incoming.method ?? 'GET',
        path: parsed.pathname,
        query: parsed.searchParams,
        body: raw === '' ? undefined : JSON.parse(raw),
      }
      requests.push(request)
      const handler = handlers[`${request.method} ${request.path}`]
      const answer: StandInAnswer = handler
        ? handler(request)
        : {
            status: 404,
            body: { type: 'about:blank', title: 'Not found', status: 404, code: 'DEVOPS-NOT-FOUND-01' },
            contentType: 'application/problem+json',
          }
      if (answer.status === 0) {
        incoming.socket.destroy()
        return
      }
      response.writeHead(answer.status, { 'content-type': answer.contentType ?? 'application/json' })
      response.end(answer.body === undefined ? undefined : JSON.stringify(answer.body))
    })
  })
  await new Promise<void>((resolve) => server.listen(0, '127.0.0.1', resolve))
  const { port } = server.address() as AddressInfo
  return {
    url: `http://127.0.0.1:${port}`,
    requests,
    async close(): Promise<void> {
      server.closeAllConnections()
      await new Promise<void>((resolve, reject) => {
        server.close((error) => (error ? reject(error) : resolve()))
      })
    },
  }
}

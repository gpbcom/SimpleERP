import { createServer } from 'node:http'
import type { AddressInfo } from 'node:net'

/** One request the stand-in received: its method, its path and its query. */
export interface ConsoleRequest {
  method: string
  path: string
  query: URLSearchParams
}

/** One answer the stand-in gives: a status and a JSON body, as `application/problem+json` for a refusal. */
export interface ConsoleAnswer {
  status: number
  body?: unknown
}

/** A running stand-in of the console's read API: its address, what it saw, and how to set its answers and stop it. */
export interface StandInConsole {
  url: string
  requests: ConsoleRequest[]
  /** Queue the answers of a path: each request takes the next one, the last one repeats. */
  answer(path: string, ...answers: ConsoleAnswer[]): void
  close(): Promise<void>
}

/** Start a real local HTTP server that records every request and answers what each test queued, else a 404 problem. */
export async function startStandInConsole(): Promise<StandInConsole> {
  const requests: ConsoleRequest[] = []
  const queues = new Map<string, ConsoleAnswer[]>()
  const server = createServer((incoming, response) => {
    const parsed = new URL(incoming.url ?? '/', 'http://stand-in')
    requests.push({ method: incoming.method ?? 'GET', path: parsed.pathname, query: parsed.searchParams })
    const queue = queues.get(parsed.pathname)
    const answer: ConsoleAnswer =
      queue === undefined || queue.length === 0
        ? { status: 404, body: { type: 'about:blank', title: 'Not found', status: 404, code: 'DEVOPS-NOT-FOUND-01' } }
        : queue.length > 1
          ? (queue.shift() as ConsoleAnswer)
          : queue[0]
    const contentType = answer.status >= 400 ? 'application/problem+json' : 'application/json'
    response.writeHead(answer.status, { 'content-type': contentType })
    response.end(answer.body === undefined ? undefined : JSON.stringify(answer.body))
  })
  await new Promise<void>((resolve) => server.listen(0, '127.0.0.1', resolve))
  const { port } = server.address() as AddressInfo
  return {
    url: `http://127.0.0.1:${port}`,
    requests,
    answer(path: string, ...answers: ConsoleAnswer[]): void {
      queues.set(path, [...answers])
    },
    async close(): Promise<void> {
      server.closeAllConnections()
      await new Promise<void>((resolve, reject) => {
        server.close((error) => (error ? reject(error) : resolve()))
      })
    },
  }
}

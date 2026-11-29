import { effectScope, toValue } from 'vue'
import { afterEach, describe, expect, it } from 'vitest'

import { PAGE_SIZE, usePagedList } from '../../src/lists/usePagedList'

interface Row {
  id: number
}

interface Page {
  items: Row[]
  total: number
}

type Query = Record<string, unknown>

class Fetcher {
  calls: Query[] = []
  private answers: Array<Page | Error> = []

  answer(...answers: Array<Page | Error>): this {
    this.answers.push(...answers)
    return this
  }

  fetchPage = async (query: Query): Promise<Page> => {
    this.calls.push({ ...query })
    const next = this.answers.shift()
    if (next === undefined) {
      return { items: [], total: 0 }
    }
    if (next instanceof Error) {
      throw next
    }
    return next
  }

  get last(): Query {
    return this.calls[this.calls.length - 1]
  }
}

function rows(count: number): Row[] {
  return Array.from({ length: count }, (_, index) => ({ id: index + 1 }))
}

describe('usePagedList', () => {
  const scopes: Array<ReturnType<typeof effectScope>> = []

  function build(fetcher: Fetcher) {
    const scope = effectScope()
    scopes.push(scope)
    return scope.run(() => usePagedList<Row>(fetcher.fetchPage))!
  }

  afterEach(() => {
    scopes.splice(0).forEach((scope) => scope.stop())
  })

  it('asks for pages of 50', () => {
    expect(PAGE_SIZE).toBe(50)
  })

  it('is loading while the first page is awaited', async () => {
    const list = build(new Fetcher().answer({ items: rows(3), total: 3 }))
    const loading = list.load()
    expect(toValue(list.state)).toBe('loading')
    await loading
  })

  it('lists the first page with its items and total', async () => {
    const list = build(new Fetcher().answer({ items: rows(50), total: 120 }))
    await list.load()
    expect(toValue(list.state)).toBe('listed')
    expect(toValue(list.items)).toHaveLength(50)
    expect(toValue(list.total)).toBe(120)
  })

  it('asks the server for a page of PAGE_SIZE', async () => {
    const fetcher = new Fetcher().answer({ items: rows(1), total: 1 })
    await build(fetcher).load()
    expect(fetcher.last.limit).toBe(PAGE_SIZE)
  })

  it('is empty when nothing is listed and no filter is set', async () => {
    const list = build(new Fetcher().answer({ items: [], total: 0 }))
    await list.load()
    expect(toValue(list.state)).toBe('empty')
  })

  it('is filtered when a filter is set and rows match', async () => {
    const list = build(new Fetcher().answer({ items: rows(2), total: 2 }))
    list.setFilter('state', 'open')
    await list.load()
    expect(toValue(list.state)).toBe('filtered')
    expect(toValue(list.total)).toBe(2)
  })

  it('is no-result when a filter is set and nothing matches', async () => {
    const list = build(new Fetcher().answer({ items: [], total: 0 }))
    list.setFilter('state', 'closed')
    await list.load()
    expect(toValue(list.state)).toBe('no-result')
  })

  it('sends the filter to the server and keeps the page size', async () => {
    const fetcher = new Fetcher().answer({ items: rows(1), total: 1 }, { items: rows(1), total: 1 })
    const list = build(fetcher)
    await list.load()
    list.setFilter('state', 'open')
    await list.load()
    expect(fetcher.last.state).toBe('open')
    expect(fetcher.last.limit).toBe(PAGE_SIZE)
  })

  it('goes back to the listed state once the filters are cleared', async () => {
    const fetcher = new Fetcher().answer({ items: [], total: 0 }, { items: rows(5), total: 5 })
    const list = build(fetcher)
    list.setFilter('state', 'closed')
    await list.load()
    expect(toValue(list.state)).toBe('no-result')
    list.clearFilters()
    await list.load()
    expect(toValue(list.state)).toBe('listed')
    expect(fetcher.last.state).toBeUndefined()
  })

  it('is in error when the page cannot be fetched', async () => {
    const list = build(new Fetcher().answer(new Error('down')))
    await list.load()
    expect(toValue(list.state)).toBe('error')
  })

  it('reloads after an error when retry is called', async () => {
    const list = build(new Fetcher().answer(new Error('down'), { items: rows(4), total: 4 }))
    await list.load()
    await list.retry()
    expect(toValue(list.state)).toBe('listed')
    expect(toValue(list.items)).toHaveLength(4)
  })
})

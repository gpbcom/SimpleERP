import { flushPromises } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import { useAgentTeamList } from '../../../../../src/views/agentTeam/shared/list/useAgentTeamList'

interface Row {
  id: number
}

interface Query {
  page?: number
  page_size?: number
  sort?: string
  view?: string
}

interface Answer {
  items: Row[]
  total: number
  page: number
  page_size: number
}

class Loader {
  queries: Query[] = []
  private answers: Array<Answer | Error> = []

  answer(...answers: Array<Answer | Error>): this {
    this.answers.push(...answers)
    return this
  }

  load = async (query: Query): Promise<Answer> => {
    this.queries.push({ ...query })
    const next = this.answers.shift() ?? { items: [], total: 0, page: 1, page_size: 50 }
    if (next instanceof Error) throw next
    return next
  }
}

const PAGE: Answer = { items: [{ id: 1 }, { id: 2 }], total: 2, page: 1, page_size: 50 }

describe('useAgentTeamList', () => {
  it('starts in the loading state', () => {
    const list = useAgentTeamList<Row>(new Loader().load)
    expect(list.state.value).toBe('loading')
  })

  it('lists the rows of the saved view after the first load', async () => {
    const list = useAgentTeamList<Row>(new Loader().answer(PAGE).load)
    await list.reload()
    expect(list.state.value).toBe('listed')
    expect(list.items.value).toEqual(PAGE.items)
    expect(list.total.value).toBe(2)
  })

  it('asks for the first page of fifty rows', async () => {
    const loader = new Loader().answer(PAGE)
    await useAgentTeamList<Row>(loader.load).reload()
    expect(loader.queries[0]).toMatchObject({ page: 1, page_size: 50 })
  })

  it('is empty when nothing is listed and no filter is set', async () => {
    const list = useAgentTeamList<Row>(new Loader().load)
    await list.reload()
    expect(list.state.value).toBe('empty')
  })

  it('is filtered once a filter returns rows', async () => {
    const list = useAgentTeamList<Row>(new Loader().answer(PAGE).load)
    list.setFilter('state', 'Running')
    await list.reload()
    expect(list.state.value).toBe('filtered')
  })

  it('has no result when a filter returns no row', async () => {
    const list = useAgentTeamList<Row>(new Loader().load)
    list.setFilter('state', 'Running')
    await list.reload()
    expect(list.state.value).toBe('no-result')
  })

  it('goes back to the saved view when the filters are cleared', async () => {
    const list = useAgentTeamList<Row>(new Loader().answer(PAGE, PAGE).load)
    list.setFilter('state', 'Running')
    await list.reload()
    list.clearFilters()
    await list.reload()
    expect(list.state.value).toBe('listed')
  })

  it('fails with the error state when the query fails', async () => {
    const list = useAgentTeamList<Row>(new Loader().answer(new Error('boom')).load)
    await list.reload()
    expect(list.state.value).toBe('error')
  })

  it('retries the same query after an error', async () => {
    const loader = new Loader().answer(new Error('boom'), PAGE)
    const list = useAgentTeamList<Row>(loader.load)
    await list.reload()
    await list.retry()
    await flushPromises()
    expect(list.state.value).toBe('listed')
    expect(loader.queries).toHaveLength(2)
  })

  it('sends the sort with the next query', async () => {
    const loader = new Loader().answer(PAGE)
    const list = useAgentTeamList<Row>(loader.load)
    list.setSort('name')
    await list.reload()
    expect(loader.queries[0]?.sort).toContain('name')
  })

  it('sends the chosen saved view with the next query', async () => {
    const loader = new Loader().answer(PAGE)
    const list = useAgentTeamList<Row>(loader.load)
    list.setView('mine')
    await list.reload()
    expect(loader.queries[0]?.view).toBe('mine')
  })
})

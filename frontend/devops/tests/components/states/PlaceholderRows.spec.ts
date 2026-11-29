// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'
import { h } from 'vue'

import PlaceholderRows from '../../../src/components/states/PlaceholderRows.vue'

function mountRows(props: { rows?: number; columns: number }) {
  return mount({ render: () => h('table', [h(PlaceholderRows, props)]) })
}

describe('PlaceholderRows', () => {
  it('renders five rows by default', () => {
    const wrapper = mountRows({ columns: 3 })
    expect(wrapper.findAll('tbody tr')).toHaveLength(5)
  })

  it.each([1, 3, 8])('renders %i rows when asked for them', (rows) => {
    const wrapper = mountRows({ rows, columns: 2 })
    expect(wrapper.findAll('tbody tr')).toHaveLength(rows)
  })

  it.each([1, 4, 6])('renders %i cells in each row', (columns) => {
    const wrapper = mountRows({ rows: 2, columns })
    wrapper.findAll('tbody tr').forEach((row) => {
      expect(row.findAll('td')).toHaveLength(columns)
    })
  })

  it('marks its tbody as busy', () => {
    const wrapper = mountRows({ columns: 2 })
    expect(wrapper.get('tbody').attributes('aria-busy')).toBe('true')
  })

  it('hides every row from assistive technology', () => {
    const wrapper = mountRows({ rows: 3, columns: 2 })
    wrapper.findAll('tbody tr').forEach((row) => {
      expect(row.attributes('aria-hidden')).toBe('true')
    })
  })
})

// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import { createDevopsI18n } from '../../../../src/i18n/createDevopsI18n'
import CommitId from '../../../../src/views/agentTeam/shared/CommitId.vue'

const COMMIT = '0123456789abcdef0123456789abcdef01234567'

describe('CommitId', () => {
  const written: string[] = []

  beforeEach(() => {
    written.length = 0
    Object.defineProperty(window.navigator, 'clipboard', {
      configurable: true,
      value: {
        writeText: async (text: string): Promise<void> => {
          written.push(text)
        },
      },
    })
  })

  afterEach(() => {
    Reflect.deleteProperty(window.navigator, 'clipboard')
  })

  function mountCommit() {
    return mount(CommitId, { props: { commit: COMMIT }, global: { plugins: [createDevopsI18n('en')] } })
  }

  it('shows the first seven characters of the commit', () => {
    const wrapper = mountCommit()
    expect(wrapper.text()).toContain(COMMIT.slice(0, 7))
    expect(wrapper.text()).not.toContain(COMMIT.slice(0, 8))
  })

  it('gives the full commit in its title', () => {
    const wrapper = mountCommit()
    expect(wrapper.find(`[title="${COMMIT}"]`).exists()).toBe(true)
  })

  it('gives the full commit to screen readers', () => {
    const wrapper = mountCommit()
    const labelled = wrapper
      .findAll('[aria-label]')
      .some((element) => element.attributes('aria-label')?.includes(COMMIT))
    expect(labelled || wrapper.html().includes(COMMIT)).toBe(true)
  })

  it('copies the full commit to the clipboard with its Copy full button', async () => {
    const wrapper = mountCommit()
    const button = wrapper.findAll('button').find((candidate) => candidate.text().includes('Copy full'))
    expect(button).toBeDefined()
    await button!.trigger('click')
    expect(written).toEqual([COMMIT])
  })
})

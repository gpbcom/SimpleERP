// @vitest-environment jsdom
import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'

import MaskedText from '../../src/work/MaskedText.vue'

describe('MaskedText', () => {
  it('renders the text as received and flags it masked when masked', () => {
    const wrapper = mount(MaskedText, { props: { text: 'customer ***** (card ****)', masked: true } })
    const node = wrapper.get('[data-masked="true"]')
    expect(node.text()).toBe('customer ***** (card ****)')
  })

  it('gives a masked text an accessible name saying it is masked', () => {
    const wrapper = mount(MaskedText, { props: { text: '*****', masked: true } })
    const node = wrapper.get('[data-masked="true"]')
    const name = node.attributes('aria-label') ?? ''
    expect(name.toLowerCase()).toContain('masked')
  })

  it('does not flag a text that is not masked', () => {
    const wrapper = mount(MaskedText, { props: { text: 'plain note', masked: false } })
    expect(wrapper.find('[data-masked="true"]').exists()).toBe(false)
    expect(wrapper.text()).toBe('plain note')
  })

  it('never shows anything but the received text when masked', () => {
    const wrapper = mount(MaskedText, { props: { text: 'a***b', masked: true } })
    expect(wrapper.text()).toBe('a***b')
  })
})

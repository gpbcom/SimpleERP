<script setup lang="ts">
import { computed, ref } from 'vue'

import { useSharedText } from './useScreenState'

const SHORT_LENGTH = 7
const props = defineProps<{ commit: string }>()
const t = useSharedText()
const copied = ref(false)
const short = computed(() => props.commit.slice(0, SHORT_LENGTH))

async function copy(): Promise<void> {
  await navigator.clipboard.writeText(props.commit)
  copied.value = true
}
</script>

<template>
  <span class="commit-id">
    <code
      :title="commit"
      :aria-label="commit"
    >{{ short }}</code>
    <button
      type="button"
      class="commit-id__copy"
      @click="copy"
    >{{ copied ? t('copied') : t('copyFull') }}</button>
  </span>
</template>

<style scoped>
.commit-id { display: inline-flex; align-items: center; gap: var(--space-2); }
.commit-id__copy { background: none; border: 1px solid var(--color-border); border-radius: var(--radius-field); color: inherit; cursor: pointer; font: inherit; padding: 0 var(--space-2); }
</style>

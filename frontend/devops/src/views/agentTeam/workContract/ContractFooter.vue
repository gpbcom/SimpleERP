<script setup lang="ts">
import { computed, ref } from 'vue'

import { useWorkContractText } from './useWorkContractText'

const props = defineProps<{ studyNoteUrl: string | null; final: boolean }>()
const emit = defineEmits<{
  (event: 'revise', comment: string): void
  (event: 'approve'): void
  (event: 'stop'): void
}>()

const t = useWorkContractText()
const dialog = ref<'revise' | 'stop' | null>(null)
const comment = ref('')
const canSend = computed(() => comment.value.trim() !== '')

function close(): void {
  dialog.value = null
  comment.value = ''
}

function sendRevision(): void {
  if (!canSend.value) return
  emit('revise', comment.value.trim())
  close()
}

function confirmStop(): void {
  emit('stop')
  close()
}
</script>

<template>
  <footer class="contract-footer">
    <a
      v-if="props.studyNoteUrl"
      class="contract-footer__button"
      :href="props.studyNoteUrl"
    >{{ t('actions.openTheStudyNote') }}</a>
    <span class="contract-footer__spacer" />
    <template v-if="!props.final">
      <button
        type="button"
        class="contract-footer__button contract-footer__button--danger"
        @click="dialog = 'stop'"
      >
        {{ t('actions.stopTheRun') }}
      </button>
      <button
        type="button"
        class="contract-footer__button"
        @click="dialog = 'revise'"
      >
        {{ t('actions.askForARevision') }}
      </button>
      <button
        type="button"
        class="contract-footer__button contract-footer__button--primary"
        @click="emit('approve')"
      >
        {{ t('actions.approveTheContract') }}
      </button>
    </template>
    <p
      v-else
      class="contract-footer__note"
    >
      {{ t('states.readOnly') }}
    </p>

    <div
      v-if="dialog"
      class="contract-footer__veil"
      @keydown.esc="close"
    >
      <div
        class="contract-footer__dialog"
        role="dialog"
        aria-modal="true"
        :aria-label="dialog === 'revise' ? t('actions.askForARevision') : t('actions.stopTheRun')"
      >
        <template v-if="dialog === 'revise'">
          <label>
            {{ t('fields.comment') }}
            <textarea
              v-model="comment"
              rows="4"
              autofocus
            />
          </label>
          <div class="contract-footer__row">
            <button
              type="button"
              class="contract-footer__button"
              @click="close"
            >
              {{ t('actions.cancel') }}
            </button>
            <button
              type="button"
              class="contract-footer__button contract-footer__button--primary"
              :disabled="!canSend"
              @click="sendRevision"
            >
              {{ t('actions.askForARevision') }}
            </button>
          </div>
        </template>
        <template v-else>
          <p>{{ t('actions.stopTheRunWhy') }}</p>
          <div class="contract-footer__row">
            <button
              type="button"
              class="contract-footer__button"
              @click="close"
            >
              {{ t('actions.cancel') }}
            </button>
            <button
              type="button"
              class="contract-footer__button contract-footer__button--danger"
              @click="confirmStop"
            >
              {{ t('actions.stopTheRun') }}
            </button>
          </div>
        </template>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.contract-footer { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-3); margin-top: var(--space-5); }
.contract-footer__spacer { flex: 1; }
.contract-footer__note { margin: 0; color: var(--color-text-muted); }
.contract-footer__button { display: inline-flex; align-items: center; min-height: var(--field-height); padding: 0 var(--space-4); border: 1px solid var(--color-border-strong); border-radius: var(--radius-field); background: var(--color-surface); color: var(--color-text); font: inherit; font-weight: 500; text-decoration: none; cursor: pointer; }
.contract-footer__button--primary { background: var(--color-primary); border-color: var(--color-primary); color: var(--color-surface); }
.contract-footer__button--danger { border-color: var(--color-error); color: var(--color-error); }
.contract-footer__button:disabled { opacity: 0.5; cursor: not-allowed; }
.contract-footer__veil { position: fixed; inset: 0; z-index: 1000; display: flex; align-items: center; justify-content: center; background: color-mix(in srgb, var(--color-text) 45%, transparent); }
.contract-footer__dialog { display: flex; flex-direction: column; gap: var(--space-4); width: 520px; max-width: 100%; padding: var(--space-5); border-radius: var(--radius-panel); background: var(--color-surface); box-shadow: var(--elevation-2); }
.contract-footer__dialog label { display: flex; flex-direction: column; gap: var(--space-2); font-weight: 500; }
.contract-footer__dialog textarea { font: inherit; padding: var(--space-2); border: 1px solid var(--color-border-strong); border-radius: var(--radius-field); }
.contract-footer__row { display: flex; justify-content: flex-end; gap: var(--space-3); }
</style>

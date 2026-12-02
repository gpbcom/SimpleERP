<script setup lang="ts">
import { useContractApprovalText } from './useContractApprovalText'

const props = defineProps<{ contractId: string; version: number; locked: boolean; busy: boolean }>()
const comment = defineModel<string>('comment', { required: true })
const emit = defineEmits<{
  (event: 'approve'): void
  (event: 'revise'): void
  (event: 'refuse'): void
}>()
const t = useContractApprovalText()
</script>

<template>
  <footer class="approval-footer">
    <label class="approval-footer__comment">
      {{ t('fields.comment') }}
      <textarea
        v-model="comment"
        rows="2"
        :disabled="props.locked"
      />
    </label>
    <div class="approval-footer__row">
      <RouterLink
        class="approval-footer__button"
        :to="{ name: 'agentTeamWorkContract', params: { contractId: props.contractId } }"
      >
        {{ t('actions.openTheContract') }}
      </RouterLink>
      <span class="approval-footer__spacer" />
      <button
        type="button"
        class="approval-footer__button approval-footer__button--danger"
        :disabled="props.locked || props.busy"
        @click="emit('refuse')"
      >
        {{ t('actions.refuseAndStopTheRun') }}
      </button>
      <button
        type="button"
        class="approval-footer__button"
        :disabled="props.locked || props.busy"
        @click="emit('revise')"
      >
        {{ t('actions.askForARevision') }}
      </button>
      <button
        type="button"
        class="approval-footer__button approval-footer__button--primary"
        :disabled="props.locked || props.busy"
        @click="emit('approve')"
      >
        {{ t('actions.approveVersion', { version: String(props.version) }) }}
      </button>
    </div>
  </footer>
</template>

<style scoped>
.approval-footer { display: flex; flex-direction: column; gap: var(--space-3); }
.approval-footer__comment { display: flex; flex-direction: column; gap: var(--space-2); font-weight: 500; }
.approval-footer__comment textarea { font: inherit; padding: var(--space-2); border: 1px solid var(--color-border-strong); border-radius: var(--radius-field); }
.approval-footer__row { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-3); }
.approval-footer__spacer { flex: 1; }
.approval-footer__button { display: inline-flex; align-items: center; min-height: var(--field-height); padding: 0 var(--space-4); border: 1px solid var(--color-border-strong); border-radius: var(--radius-field); background: var(--color-surface); color: var(--color-text); font: inherit; font-weight: 500; text-decoration: none; cursor: pointer; }
.approval-footer__button--primary { background: var(--color-primary); border-color: var(--color-primary); color: var(--color-surface); }
.approval-footer__button--danger { border-color: var(--color-error); color: var(--color-error); }
.approval-footer__button:disabled { opacity: 0.5; cursor: not-allowed; }
</style>

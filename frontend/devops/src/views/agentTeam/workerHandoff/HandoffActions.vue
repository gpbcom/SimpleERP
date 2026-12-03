<script setup lang="ts">
import { computed, inject, ref } from 'vue'
import { RouterLink } from 'vue-router'

import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import FormField from '@/components/shared/FormField.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'

import { STOPPABLE, type HandoffRecord } from './workerHandoffTypes'

const props = defineProps<{ item: HandoffRecord; maintainer: boolean; failed: boolean }>()
const emit = defineEmits<{
  (event: 'clear-blocker', decision: string): void
  (event: 'stop-run'): void
}>()

const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(`agentTeam.workerHandoff.${key}`) : key)

const panel = ref<'none' | 'clear' | 'stop'>('none')
const decision = ref('')
const canClear = computed(() => props.maintainer && props.item.state === 'Blocked')
const canStop = computed(() => props.maintainer && STOPPABLE.includes(props.item.state))
const missing = computed(() => decision.value.trim() === '')

function submitDecision(): void {
  if (missing.value) return
  emit('clear-blocker', decision.value.trim())
  panel.value = 'none'
  decision.value = ''
}

function confirmStop(): void {
  emit('stop-run')
  panel.value = 'none'
}
</script>

<template>
  <footer class="handoff-actions">
    <ErrorMessage
      v-if="failed"
      :title="t('actionFailed')"
      :why="t('actionFailedWhy')"
    />
    <div class="handoff-actions__row">
      <a
        :href="item.branch_url"
        target="_blank"
        rel="noopener noreferrer"
      >{{ t('actions.openTheBranch') }}</a>
      <RouterLink :to="`/agent-team/contracts/${encodeURIComponent(item.contract.id)}`">
        {{ t('actions.openTheContract') }}
      </RouterLink>
      <button
        v-if="canClear"
        type="button"
        @click="panel = 'clear'"
      >
        {{ t('actions.clearTheBlocker') }}
      </button>
      <button
        v-if="canStop"
        type="button"
        @click="panel = 'stop'"
      >
        {{ t('actions.stopTheRun') }}
      </button>
    </div>

    <form
      v-if="panel === 'clear'"
      class="handoff-actions__panel"
      @submit.prevent="submitDecision"
    >
      <FormField
        id="handoff-decision"
        :label="t('decision')"
        :help="t('decisionHelp')"
        required
      >
        <template #default="{ id, describedby }">
          <textarea
            :id="id"
            v-model="decision"
            :aria-describedby="describedby"
            rows="3"
          />
        </template>
      </FormField>
      <div class="handoff-actions__row">
        <button
          type="submit"
          :disabled="missing"
        >
          {{ t('actions.clearTheBlocker') }}
        </button>
        <button
          type="button"
          @click="panel = 'none'"
        >
          {{ t('actions.cancel') }}
        </button>
      </div>
    </form>

    <div
      v-if="panel === 'stop'"
      class="handoff-actions__panel"
    >
      <p>{{ t('stopWhy') }}</p>
      <div class="handoff-actions__row">
        <button
          type="button"
          @click="confirmStop"
        >
          {{ t('actions.stopTheRun') }}
        </button>
        <button
          type="button"
          @click="panel = 'none'"
        >
          {{ t('actions.cancel') }}
        </button>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.handoff-actions { display: flex; flex-direction: column; gap: var(--space-3); }
.handoff-actions__row { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-3); }
.handoff-actions__panel { display: flex; flex-direction: column; gap: var(--space-2); padding: var(--space-3); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
.handoff-actions__panel p { margin: 0; }
a { color: var(--color-primary); }
</style>

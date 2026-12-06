<script setup lang="ts">
import { inject } from 'vue'

import { AGENT_PERMISSIONS } from '@/api/agentRun/agentRightTypes'
import type { AgentPermission } from '@/api/agentRun/agentRightTypes'
import { i18nKey } from '@/i18n/createDevopsI18n'

defineProps<{
  repository: string
  granted: Record<string, boolean>
  refused: Record<string, boolean>
  readOnly: boolean
  offline: boolean
  saving: boolean
}>()

const emit = defineEmits<{
  (event: 'update:repository', value: string): void
  (event: 'toggle', permission: AgentPermission, value: boolean): void
  (event: 'save'): void
}>()

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n

function onRepository(event: Event): void {
  const value = (event.target as HTMLInputElement).value.trim()
  if (value !== '') emit('update:repository', value)
}

function onToggle(permission: AgentPermission, event: Event): void {
  emit('toggle', permission, (event.target as HTMLInputElement).checked)
}
</script>

<template>
  <form
    class="rights"
    @submit.prevent="emit('save')"
  >
    <label class="rights__repository">
      <span>{{ t('agentRun.agentRights.repository') }}</span>
      <input
        data-testid="repository-input"
        type="text"
        :value="repository"
        :disabled="offline"
        @change="onRepository"
      >
    </label>
    <h2>{{ t('agentRun.agentRights.rights') }}</h2>
    <ul class="rights__list">
      <li
        v-for="permission in AGENT_PERMISSIONS"
        :key="permission"
        class="rights__row"
        data-testid="right-row"
        :data-permission="permission"
      >
        <label>
          <input
            data-testid="right-toggle"
            type="checkbox"
            :checked="granted[permission] === true"
            :disabled="readOnly || offline"
            @change="onToggle(permission, $event)"
          >
          <span>{{ t(`agentRun.agentRights.permission.${permission.replaceAll('_', '-')}`) }}</span>
        </label>
        <p
          v-if="refused[permission]"
          class="rights__refused"
          data-testid="right-refused"
        >
          {{ t('agentRun.agentRights.refused') }}
        </p>
      </li>
    </ul>
    <button
      v-if="!readOnly"
      type="submit"
      data-testid="save-rights"
      :disabled="offline || saving"
    >
      {{ t('agentRun.agentRights.save') }}
    </button>
  </form>
</template>

<style scoped>
.rights { display: flex; flex-direction: column; gap: var(--space-3); align-items: flex-start; }
.rights__repository { display: flex; flex-direction: column; gap: var(--space-1); }
.rights__list { margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: var(--space-2); }
.rights__row label { display: flex; align-items: center; gap: var(--space-2); }
.rights__refused { margin: 0; color: var(--color-error); font-weight: 600; }
h2 { margin: 0; font-size: 1rem; }
</style>

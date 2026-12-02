<script setup lang="ts">
import { computed } from 'vue'

import type { IntegrationResource } from '@/api/agentTeam/agentTeamTypes'

import CommitId from '../shared/CommitId.vue'
import { useIntegrationLocale, useIntegrationText } from './useIntegrationText'

type Conflict = NonNullable<IntegrationResource['conflict']>

const props = defineProps<{ conflict: Conflict; canOpen: boolean }>()
const t = useIntegrationText()
const locale = useIntegrationLocale()

const time = computed(() =>
  new Intl.DateTimeFormat(locale, { hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).format(
    new Date(props.conflict.sent_to_architect_at),
  ),
)
</script>

<template>
  <section
    class="conflict-panel"
    :aria-label="t('conflict.title')"
  >
    <h2>! {{ t('conflict.title') }}</h2>
    <ul>
      <li
        v-for="file in conflict.files"
        :key="file"
      >
        <code>{{ file }}</code>
      </li>
    </ul>
    <p>{{ t('conflict.roles') }}: {{ conflict.roles.join(', ') }}</p>
    <p>
      {{ t('conflict.commits') }}:
      <CommitId
        v-for="commit in conflict.commits"
        :key="commit"
        :commit="commit"
      />
    </p>
    <p>{{ t('conflict.sent', { time }) }} {{ t('conflict.waits', { version: conflict.contract_version_waiting }) }}</p>
    <RouterLink
      v-if="canOpen"
      :to="{ name: 'agentTeamContractApproval' }"
    >
      {{ t('actions.openTheContract') }}
    </RouterLink>
  </section>
</template>

<style scoped>
.conflict-panel { padding: var(--space-4); border: 1px solid var(--color-error); border-radius: var(--radius-panel); }
h2, p { margin: 0 0 var(--space-2); }
</style>

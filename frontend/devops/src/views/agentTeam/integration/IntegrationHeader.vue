<script setup lang="ts">
import type { IntegrationResource } from '@/api/agentTeam/agentTeamTypes'

import CommitId from '../shared/CommitId.vue'
import StateBadge from '../../../components/shared/StateBadge.vue'
import { useIntegrationText } from './useIntegrationText'

defineProps<{ item: IntegrationResource }>()
const t = useIntegrationText()

function stateLabel(state: string): string {
  const key = `runStates.${state}`
  const label = t(key)
  return label === key ? state : label
}
</script>

<template>
  <header class="integration-header">
    <h1>{{ t('title') }}</h1>
    <span>{{ t('header.run', { run: item.run }) }}</span>
    <span>{{ t('header.ticket', { ticket: item.ticket }) }}</span>
    <span>{{ t('header.branch') }} <code>{{ item.branch }}</code></span>
    <span>{{ t('header.startingCommit') }} <CommitId :commit="item.starting_commit" /></span>
    <span>
      {{ t('header.state') }}
      <StateBadge
        :label="stateLabel(item.state)"
        :tone="item.state === 'finished' ? 'success' : 'neutral'"
      />
    </span>
  </header>
</template>

<style scoped>
.integration-header { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-4); }
h1 { margin: 0; }
</style>

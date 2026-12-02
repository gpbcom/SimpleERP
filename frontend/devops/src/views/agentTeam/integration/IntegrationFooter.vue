<script setup lang="ts">
import type { IntegrationResource } from '@/api/agentTeam/agentTeamTypes'

import CommitId from '../shared/CommitId.vue'
import { useIntegrationText } from './useIntegrationText'

defineProps<{ item: IntegrationResource; canAct: boolean; busy: boolean }>()
defineEmits<{ (event: 'stop'): void }>()
const t = useIntegrationText()
</script>

<template>
  <footer class="integration-footer">
    <p>
      {{ t('candidate.title') }}:
      <CommitId
        v-if="item.candidate_commit"
        :commit="item.candidate_commit"
      />
      <template v-else>
        {{ t('candidate.none') }}
      </template>
    </p>
    <p v-if="item.checks.length === 0">
      {{ t('candidate.checks') }}: {{ t('candidate.noChecks') }}
    </p>
    <template v-else>
      <h2>{{ t('candidate.checks') }}</h2>
      <ul>
        <li
          v-for="check in item.checks"
          :key="check.command"
        >
          <code>{{ check.command }}</code>
          {{ t('candidate.exitCode', { code: check.exit_code }) }}
        </li>
      </ul>
    </template>
    <nav
      v-if="canAct"
      class="integration-footer__actions"
    >
      <a
        :href="item.branch_url"
        target="_blank"
        rel="noopener noreferrer"
      >{{ t('actions.openTheBranch') }}</a>
      <RouterLink
        v-if="item.verification_id"
        :to="{ name: 'agentTeamVerification', params: { verificationId: item.verification_id } }"
      >
        {{ t('actions.openTheVerification') }}
      </RouterLink>
      <button
        type="button"
        :disabled="busy"
        @click="$emit('stop')"
      >
        {{ t('actions.stopTheRun') }}
      </button>
    </nav>
  </footer>
</template>

<style scoped>
.integration-footer__actions { display: flex; gap: var(--space-4); align-items: center; }
h2, p { margin: 0 0 var(--space-2); }
</style>

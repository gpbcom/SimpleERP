<script setup lang="ts">
import { computed } from 'vue'

import CommitId from '../shared/CommitId.vue'
import type { RunRow } from './runResumeTypes'
import { useRunResumeText } from './useRunResumeText'

const props = defineProps<{ checkpoint: RunRow }>()
const t = useRunResumeText()

function countOf(commits: number | string[]): number {
  return Array.isArray(commits) ? commits.length : commits
}

const total = computed(() => props.checkpoint.worker_branches.reduce((sum, branch) => sum + countOf(branch.commits), 0))
const interventions = computed(
  () => props.checkpoint.metrics.maintainer_interventions ?? props.checkpoint.metrics.interventions ?? 0,
)
</script>

<template>
  <section
    class="run-checkpoint"
    :aria-label="t('checkpoint.title', { run: checkpoint.run })"
  >
    <h2>{{ t('checkpoint.title', { run: checkpoint.run }) }}</h2>
    <dl>
      <dt>{{ t('checkpoint.startingCommit') }}</dt>
      <dd><CommitId :commit="checkpoint.starting_commit" /></dd>
      <dt>{{ t('checkpoint.branches', { branches: checkpoint.worker_branches.length, commits: total }) }}</dt>
      <dd>
        <ul>
          <li
            v-for="branch in checkpoint.worker_branches"
            :key="branch.branch"
          >
            <code>{{ branch.branch }}</code>
            <span> {{ t('values.commits', { count: countOf(branch.commits) }) }}</span>
          </li>
        </ul>
      </dd>
      <dt>{{ t('checkpoint.integration') }}</dt>
      <dd>
        <CommitId
          v-if="checkpoint.verified_commit"
          :commit="checkpoint.verified_commit"
        />
        <template v-else>
          {{ t('checkpoint.none') }}
        </template>
      </dd>
      <dt>{{ t('checkpoint.draftPullRequest') }}</dt>
      <dd>{{ checkpoint.draft_pull_request ? `#${checkpoint.draft_pull_request}` : t('checkpoint.none') }}</dd>
      <dt>{{ t('checkpoint.repairCycles') }}</dt>
      <dd>{{ checkpoint.metrics.repair_cycles }}</dd>
      <dt>{{ t('checkpoint.interventions') }}</dt>
      <dd>{{ interventions }}</dd>
      <dt>{{ t('checkpoint.nextStage') }}</dt>
      <dd>{{ checkpoint.next_stage ? t(`stages.${checkpoint.next_stage}`) : t('checkpoint.none') }}</dd>
    </dl>
  </section>
</template>

<style scoped>
.run-checkpoint { padding: var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
h2 { margin: 0 0 var(--space-3); font-size: 1.125rem; }
dl { display: grid; grid-template-columns: max-content 1fr; gap: var(--space-2) var(--space-4); margin: 0; }
dt { color: var(--color-text-muted); }
dd { margin: 0; }
ul { margin: 0; padding: 0; list-style: none; }
</style>

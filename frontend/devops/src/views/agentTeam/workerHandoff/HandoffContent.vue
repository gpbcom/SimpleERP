<script setup lang="ts">
import { computed, inject } from 'vue'

import DataTable, { type DataTableColumn } from '@/components/shared/DataTable.vue'
import StateBadge from '@/components/shared/StateBadge.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'

import CommitId from '../shared/CommitId.vue'
import { BADGE_TONES, type HandoffRecord } from './workerHandoffTypes'

const props = defineProps<{ item: HandoffRecord }>()
const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(`agentTeam.workerHandoff.${key}`) : key)

const commitColumns = computed<DataTableColumn[]>(() => [
  { key: 'position', label: t('columns.position') },
  { key: 'id', label: t('columns.commit') },
  { key: 'message', label: t('columns.message') },
])
const checkColumns = computed<DataTableColumn[]>(() => [
  { key: 'name', label: t('columns.check') },
  { key: 'command', label: t('columns.command') },
  { key: 'exit_code', label: t('columns.exitCode') },
  { key: 'matches', label: t('columns.matches') },
])
const commitRows = computed(() =>
  props.item.commits.map((commit, index) => ({ key: commit.id, position: index + 1, ...commit })),
)
const checkRows = computed(() =>
  props.item.checks.map((check) => ({
    key: check.command,
    ...check,
    matches: t(check.matches_recorded_run ? 'yes' : 'no'),
  })),
)
</script>

<template>
  <div class="handoff">
    <header class="handoff__head">
      <span class="handoff__role">{{ item.role }}</span>
      <StateBadge
        :label="t(`badges.${item.state.toLowerCase()}`)"
        :tone="BADGE_TONES[item.state]"
      />
    </header>

    <dl class="handoff__facts">
      <div>
        <dt>{{ t('fields.worktree') }}</dt>
        <dd>{{ item.worktree }}</dd>
      </div>
      <div>
        <dt>{{ t('fields.branch') }}</dt>
        <dd>{{ item.branch }}</dd>
      </div>
      <div>
        <dt>{{ t('fields.startingCommit') }}</dt>
        <dd>
          <CommitId :commit="item.starting_commit" /> <span>({{ t('contractMark') }})</span>
        </dd>
      </div>
    </dl>

    <section
      v-if="item.state === 'Refused' && item.reason"
      class="handoff__refusal"
      role="status"
    >
      <strong>{{ t('fields.reason') }}</strong>
      <p>{{ item.reason }}</p>
    </section>

    <section>
      <h2>{{ t('fields.commits') }}</h2>
      <DataTable
        :label="t('fields.commits')"
        :columns="commitColumns"
        :rows="commitRows"
        row-key="key"
      >
        <template #cell-id="{ value }">
          <CommitId :commit="String(value)" />
        </template>
      </DataTable>
    </section>

    <section>
      <h2>{{ t('fields.changedFiles') }}</h2>
      <ul class="handoff__files">
        <li
          v-for="file in item.changed_files"
          :key="file"
        >
          <code>{{ file }}</code>
        </li>
      </ul>
    </section>

    <section>
      <h2>{{ t('fields.checks') }}</h2>
      <DataTable
        :label="t('fields.checks')"
        :columns="checkColumns"
        :rows="checkRows"
        row-key="key"
      />
    </section>

    <section>
      <h2>{{ t('fields.blockers') }}</h2>
      <p v-if="item.blockers.length === 0">
        {{ t('noBlockers') }}
      </p>
      <ul v-else>
        <li
          v-for="blocker in item.blockers"
          :key="blocker"
        >
          {{ blocker }}
        </li>
      </ul>
    </section>
  </div>
</template>

<style scoped>
.handoff { display: flex; flex-direction: column; gap: var(--space-4); }
.handoff__head { display: flex; align-items: center; gap: var(--space-3); }
.handoff__role { font-weight: 600; }
.handoff__facts { display: flex; flex-wrap: wrap; gap: var(--space-4); margin: 0; }
.handoff__facts dt { font-size: 0.8125rem; color: var(--color-text-muted); }
.handoff__facts dd { margin: 0; }
.handoff__refusal { padding: var(--space-3); border: 1px solid var(--color-error); border-radius: var(--radius-panel); }
.handoff__refusal p { margin: 0; }
.handoff__files { margin: 0; padding-left: var(--space-4); }
h2 { margin: 0 0 var(--space-2); font-size: 1rem; }
</style>

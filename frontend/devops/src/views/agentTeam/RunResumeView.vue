<script setup lang="ts">
import { computed } from 'vue'

import ErrorMessage from '@/components/ErrorMessage.vue'

import RunActions from './runResume/RunActions.vue'
import RunCheckpoint from './runResume/RunCheckpoint.vue'
import RunsHeader from './runResume/RunsHeader.vue'
import RunsTable from './runResume/RunsTable.vue'
import { useRunResume } from './runResume/useRunResume'
import { useRunResumeText } from './runResume/useRunResumeText'
import DesktopOnlyNotice from './shared/DesktopOnlyNotice.vue'
import LoadingPlaceholder from './shared/LoadingPlaceholder.vue'
import OfflineNotice from './shared/OfflineNotice.vue'

const t = useRunResumeText()
const resume = useRunResume()
const { screen, selected, checkpoint, checkpointFailure, actionFailure, can, busy, counts, runs, repository } = resume

const FINAL_STATES = ['finished', 'abandoned']

const readOnly = computed(() => selected.value !== null && FINAL_STATES.includes(selected.value.state))
const repositories = computed(() => [...new Set([repository.value, ...runs.value.map((run) => run.repository)])])
const checkpointWhy = computed(() => {
  const failure = checkpointFailure.value
  if (!failure) return ''
  return failure.code === 'DEVOPS-RUN-CHECKPOINT-COMMIT-MISSING'
    ? t('states.commitMissing', { commit: String(failure.values.commit ?? '') })
    : t('states.unreadable', { run: String(selected.value?.run ?? '') })
})
</script>

<template>
  <OfflineNotice :reload="() => undefined">
    <DesktopOnlyNotice>
      <main class="run-resume">
        <template v-if="screen.state.value === 'loading'">
          <h1>{{ t('title') }}</h1>
          <p>{{ t('states.loading') }}</p>
          <LoadingPlaceholder />
        </template>

        <template v-else-if="screen.state.value === 'error'">
          <h1>{{ t('title') }}</h1>
          <ErrorMessage
            :title="t('states.error')"
            :why="t('states.errorWhy')"
            :reference="resume.listCode.value"
            :reference-label="t('states.code')"
          />
        </template>

        <template v-else>
          <RunsHeader
            :repository="repository"
            :repositories="repositories"
            :counts="counts"
            @update:repository="resume.changeRepository"
          />

          <template v-if="screen.state.value === 'empty'">
            <p>{{ t('states.empty') }}</p>
            <p>{{ t('states.emptyWhy') }}</p>
          </template>

          <template v-else>
            <RunsTable
              :runs="runs"
              :selected="selected?.run ?? null"
              @select="resume.select"
            />
            <p
              v-if="readOnly"
              role="status"
            >
              {{ t('states.readOnly') }}
            </p>
            <ErrorMessage
              v-if="checkpointFailure"
              :title="t('states.checkpointTitle')"
              :why="checkpointWhy"
              :reference="checkpointFailure.code"
              :reference-label="t('states.code')"
            />
            <RunCheckpoint
              v-else-if="checkpoint"
              :checkpoint="checkpoint"
            />
            <ErrorMessage
              v-if="actionFailure"
              :title="t('states.actionFailed')"
              :reference="actionFailure.code"
              :reference-label="t('states.code')"
            />
            <RunActions
              :can="can"
              :busy="busy"
              @rerun="resume.rerun"
              @open="resume.openCheckpoint"
              @abandon="resume.abandon"
              @move="resume.move"
            />
          </template>
        </template>
      </main>
    </DesktopOnlyNotice>
  </OfflineNotice>
</template>

<style scoped>
.run-resume { display: flex; flex-direction: column; gap: var(--space-4); }
h1, p { margin: 0; }
</style>

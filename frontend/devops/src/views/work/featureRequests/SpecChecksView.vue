<script setup lang="ts">
import { inject } from 'vue'
import { RouterLink, useRoute } from 'vue-router'

import { createWorkClient } from '@/api/work/workClient'
import type { SpecCheckReport } from '@/api/work/workTypes'
import { i18nKey } from '@/i18n/createDevopsI18n'
import StateBadge from '@/components/shared/StateBadge.vue'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(key) : key)
const route = useRoute()
const client = createWorkClient()

function load(): Promise<SpecCheckReport | null> {
  return client.getRecord('spec-check-reports', String(route.params.id))
}

/** A report with no unsourced statement, no contradiction and every tool check passed (AC 5). */
function isEmpty(report: SpecCheckReport): boolean {
  return (
    report.unsourced.length === 0 &&
    report.contradictions.length === 0 &&
    report.toolChecks.every((check) => check.passed)
  )
}
</script>

<template>
  <WorkScreenFrame
    screen-id="s-f25-23"
    title-key="work.specChecks.title"
    :load="load"
    empty-key="work.specChecks.empty"
    read-only-key="work.specChecks.readOnly"
    :is-empty="isEmpty"
  >
    <template #empty="{ record }">
      <p
        v-if="record"
        class="spec-checks__review"
      >
        {{ t('work.specChecks.review') }}
      </p>
    </template>
    <template #default="{ record }">
      <div class="spec-checks">
        <p class="spec-checks__pull-request">
          <RouterLink :to="`/agent-pull-requests/${record.pullRequest.id}`">
            {{ t('work.specChecks.pullRequest') }} #{{ record.pullRequest.number }}
          </RouterLink>
          <StateBadge
            :state="record.pullRequest.state"
            :label="t(`work.specChecks.pullRequestState.${record.pullRequest.state}`)"
          />
        </p>
        <section v-if="record.unsourced.length > 0">
          <h2>{{ t('work.specChecks.unsourced') }}</h2>
          <ul>
            <li
              v-for="statement in record.unsourced"
              :key="statement"
            >
              {{ statement }}
            </li>
          </ul>
        </section>
        <section v-if="record.contradictions.length > 0">
          <h2>{{ t('work.specChecks.contradictions') }}</h2>
          <ul>
            <li
              v-for="contradiction in record.contradictions"
              :key="contradiction"
            >
              {{ contradiction }}
            </li>
          </ul>
        </section>
        <section>
          <h2>{{ t('work.specChecks.toolChecks') }}</h2>
          <ul>
            <li
              v-for="check in record.toolChecks"
              :key="check.name"
            >
              <strong>{{ t(`work.specChecks.tool.${check.name}`) }}</strong>
              <span>: {{ check.passed ? t('work.specChecks.toolPassed') : t('work.specChecks.toolFailed') }}</span>
              <ul v-if="check.findings.length > 0">
                <li
                  v-for="finding in check.findings"
                  :key="finding"
                >
                  {{ finding }}
                </li>
              </ul>
            </li>
          </ul>
        </section>
        <p class="spec-checks__result">
          <strong>{{ t('work.specChecks.result') }}</strong>
          {{ t(`work.specChecks.results.${record.result}`) }}
        </p>
      </div>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.spec-checks { display: flex; flex-direction: column; gap: var(--space-4); }
.spec-checks h2 { margin: 0 0 var(--space-2); font-size: 1rem; }
.spec-checks ul { margin: 0; padding-left: var(--space-5); }
.spec-checks__pull-request { display: flex; align-items: center; gap: var(--space-3); margin: 0; }
.spec-checks__result { margin: 0; }
.spec-checks__review { margin: 0; }
</style>

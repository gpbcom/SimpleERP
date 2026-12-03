<script setup lang="ts">
import { computed, inject } from 'vue'
import { RouterLink, useRoute } from 'vue-router'

import { workClient } from '@/api/work/workClient'
import type { AgentPullRequest } from '@/api/work/workTypes'
import { i18nKey } from '@/i18n/createDevopsI18n'
import StateBadge from '@/components/shared/StateBadge.vue'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

const route = useRoute()
const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(`work.specPullRequest.${key}`) : key)
const badge = (state: string): string => (i18n ? i18n.t(`work.states.${state}`) : state)

const id = computed(() => String(route.params.id))

async function load(): Promise<AgentPullRequest | null> {
  return workClient.getRecord('agent-pull-requests', id.value)
}

function failedCheck(record: AgentPullRequest): boolean {
  return record.checks.some((check) => !check.passed)
}
</script>

<template>
  <WorkScreenFrame
    screen-id="s-f25-06"
    title-key="work.specPullRequest.title"
    empty-key="work.specPullRequest.empty"
    read-only-key="work.specPullRequest.readOnly"
    :load="load"
  >
    <template #default="{ record }">
      <div class="pr">
        <header class="pr__head">
          <h2 class="pr__number">
            {{ t('number') }} {{ record.number }}
          </h2>
          <StateBadge
            :state="record.state"
            :label="badge(record.state)"
          />
        </header>
        <dl class="pr__facts">
          <dt>{{ t('repository') }}</dt>
          <dd>{{ record.repository }}</dd>
          <dt>{{ t('branch') }}</dt>
          <dd class="pr__mono">
            {{ record.branch }}
          </dd>
        </dl>
        <section>
          <h3>{{ t('changes') }}</h3>
          <table class="pr__table">
            <thead>
              <tr>
                <th scope="col">
                  {{ t('change') }}
                </th>
                <th scope="col">
                  {{ t('pages') }}
                </th>
              </tr>
            </thead>
            <tbody>
              <tr
                v-for="row in record.changes"
                :key="`${row.change}|${row.pages}`"
              >
                <td>{{ row.change }}</td>
                <td>{{ row.pages }}</td>
              </tr>
            </tbody>
          </table>
        </section>
        <section>
          <h3>{{ t('checks') }}</h3>
          <ul class="pr__checks">
            <li
              v-for="check in record.checks"
              :key="check.name"
            >
              <span>{{ check.name }}</span>
              <span :class="check.passed ? 'pr__ok' : 'pr__bad'">{{ check.passed ? t('passed') : t('failed') }}</span>
            </li>
          </ul>
          <p
            class="pr__next"
            data-testid="checks-next"
          >
            {{ failedCheck(record) ? t('backToAgent') : t('toReview') }}
          </p>
        </section>
        <footer class="pr__links">
          <RouterLink
            v-if="record.specCheckReport"
            :to="`/spec-check-reports/${encodeURIComponent(record.specCheckReport.id)}`"
          >
            {{ t('reportLink') }}
          </RouterLink>
          <a
            :href="record.url"
            target="_blank"
            rel="noopener noreferrer"
          >{{ t('githubLink') }}</a>
        </footer>
      </div>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.pr { display: flex; flex-direction: column; gap: var(--space-4); }
.pr__head { display: flex; align-items: center; gap: var(--space-3); }
.pr__number { margin: 0; font-size: 1.125rem; }
.pr__facts { display: grid; grid-template-columns: max-content 1fr; gap: var(--space-1) var(--space-4); margin: 0; }
.pr__facts dt { color: var(--color-text-muted); }
.pr__facts dd { margin: 0; }
.pr__mono { font-family: var(--font-mono, monospace); }
.pr__table { width: 100%; border-collapse: collapse; }
.pr__table th, .pr__table td { text-align: left; padding: var(--space-2) var(--space-3); border-bottom: 1px solid var(--color-border); }
.pr__checks { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: var(--space-2); }
.pr__checks li { display: flex; justify-content: space-between; gap: var(--space-3); }
.pr__ok { color: var(--color-success); font-weight: 600; }
.pr__bad { color: var(--color-error, var(--color-warning)); font-weight: 600; }
.pr__next { margin: var(--space-2) 0 0; font-weight: 500; }
.pr__links { display: flex; flex-wrap: wrap; gap: var(--space-4); }
</style>

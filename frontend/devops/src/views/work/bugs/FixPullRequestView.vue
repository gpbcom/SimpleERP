<script setup lang="ts">
import { inject } from 'vue'
import { useRoute } from 'vue-router'

import { createWorkClient } from '@/api/work/workClient'
import type { AgentPullRequest } from '@/api/work/workTypes'
import { i18nKey } from '@/i18n/createDevopsI18n'
import StateBadge from '@/components/shared/StateBadge.vue'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

const route = useRoute()
const i18n = inject(i18nKey)
const t = (key: string, params: Record<string, string | number> = {}): string =>
  i18n ? i18n.t(`work.fixPullRequest.${key}`, params) : key
const client = createWorkClient()

const load = (): Promise<AgentPullRequest | null> => client.getRecord('agent-pull-requests', String(route.params.id))

/** UC-F25-10 1e: a test that passed before the fix did not reproduce the bug, so the run stopped. */
function notReproduced(record: AgentPullRequest): boolean {
  return record.tests.some((test) => test.beforeFix === 'passed')
}

const toReview = (record: AgentPullRequest): boolean => record.state !== 'declined' && record.state !== 'waiting'

const outcomeText = (outcome: string | null): string => (outcome === null ? t('notRun') : t(`outcome.${outcome}`))
const toneOf = (outcome: string | null): string => (outcome === 'failed' ? 'red' : outcome === 'passed' ? 'green' : 'none')
</script>

<template>
  <WorkScreenFrame
    screen-id="s-f25-10"
    title-key="work.fixPullRequest.title"
    empty-key="work.fixPullRequest.empty"
    read-only-key="work.fixPullRequest.readOnly"
    :load="load"
  >
    <template #default="{ record }">
      <div class="fix">
        <header class="fix__head">
          <StateBadge
            :state="record.state"
            :label="t(`state.${record.state}`)"
          />
          <span>{{ record.repository }} #{{ record.number }}</span>
        </header>

        <section
          class="fix__section"
          :aria-label="t('tests')"
        >
          <h2>{{ t('tests') }}</h2>
          <table class="fix__table">
            <thead>
              <tr>
                <th scope="col">
                  {{ t('test') }}
                </th>
                <th scope="col">
                  {{ t('beforeFix') }}
                </th>
                <th scope="col">
                  {{ t('afterFix') }}
                </th>
              </tr>
            </thead>
            <tbody>
              <tr
                v-for="test in record.tests"
                :key="test.name"
              >
                <th scope="row">
                  {{ test.name }}
                </th>
                <td :class="`fix__outcome fix__outcome--${toneOf(test.beforeFix)}`">
                  {{ outcomeText(test.beforeFix) }}
                </td>
                <td :class="`fix__outcome fix__outcome--${toneOf(test.afterFix)}`">
                  {{ outcomeText(test.afterFix) }}
                </td>
              </tr>
            </tbody>
          </table>
        </section>

        <p
          v-if="notReproduced(record)"
          class="fix__stopped"
          role="status"
        >
          {{ t('notReproduced') }}
        </p>

        <template v-else>
          <section
            class="fix__section"
            :aria-label="t('fix')"
          >
            <h2>{{ t('fix') }}</h2>
            <p>
              {{ t('branch') }}: <code>{{ record.branch }}</code>
            </p>
            <ul>
              <li
                v-for="item in record.changes"
                :key="item.change"
              >
                {{ item.change }} <span class="fix__pages">({{ item.pages }})</span>
              </li>
            </ul>
            <ul class="fix__checks">
              <li
                v-for="check in record.checks"
                :key="check.name"
              >
                {{ check.name }}: {{ check.passed ? t('check.passed') : t('check.failed') }}
              </li>
            </ul>
          </section>

          <section
            class="fix__section"
            :aria-label="t('pullRequest')"
          >
            <h2>{{ t('pullRequest') }}</h2>
            <p v-if="toReview(record)">
              {{ t('toReview') }}
            </p>
            <a
              :href="record.url"
              target="_blank"
              rel="noopener noreferrer"
            >{{ t('onGithub', { number: record.number }) }}</a>
          </section>
        </template>
      </div>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.fix { display: flex; flex-direction: column; gap: var(--space-4); }
.fix__head { display: flex; align-items: center; gap: var(--space-3); flex-wrap: wrap; }
.fix__section h2 { margin: 0 0 var(--space-2); font-size: 1rem; }
.fix__table { width: 100%; border-collapse: collapse; }
.fix__table th, .fix__table td { text-align: left; padding: var(--space-2); border-bottom: 1px solid var(--color-border); overflow-wrap: anywhere; }
.fix__outcome { font-weight: 600; }
.fix__outcome--red { color: var(--color-danger); }
.fix__outcome--green { color: var(--color-success); }
.fix__stopped { margin: 0; padding: var(--space-3) var(--space-4); border: 1px solid var(--color-warning); border-radius: var(--radius-field); color: var(--color-warning); font-weight: 500; }
.fix__pages { color: var(--color-text-muted); }
</style>

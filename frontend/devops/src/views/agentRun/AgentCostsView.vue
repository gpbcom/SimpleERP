<script setup lang="ts">
import { inject, ref } from 'vue'

import { agentCostClient } from '@/api/agentRun/agentCostClient'
import type { BudgetNotice, BudgetStatus, RequestCostsPage } from '@/api/agentRun/agentCostTypes'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import FormField from '@/components/shared/FormField.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useCurrentRolesStore } from '@/stores/currentRoles/currentRoles'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

interface CostsRecord {
  readOnly: boolean
  costs: RequestCostsPage
  notices: BudgetNotice[]
}

const PAGE = 1
const SIZE = 50

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n
const roles = useCurrentRolesStore()
const budgets = ref<Record<number, BudgetStatus>>({})
const drafts = ref<Record<number, string>>({})
const failed = ref<Record<number, boolean>>({})

function euros(value: string): string {
  return `${Number(value).toFixed(2)} EUR`
}

function stateText(request: number): string {
  const budget = budgets.value[request]
  if (!budget) return ''
  if (budget.state === 'warned') return t('agentRun.agentCosts.budget.warned', { share: budget.share_pct })
  return t(`agentRun.agentCosts.budget.${budget.state}`)
}

function noticeText(notice: BudgetNotice): string {
  return t(`agentRun.agentCosts.notice.${notice.kind}`, {
    request: notice.request_id,
    threshold: notice.threshold_pct,
    spent: euros(notice.spent_eur),
    amount: euros(notice.amount_eur),
  })
}

function isEmpty(record: CostsRecord): boolean {
  return record.costs.total === 0
}

async function load(): Promise<CostsRecord> {
  await roles.load()
  const [costs, notices] = await Promise.all([agentCostClient.costs(PAGE, SIZE), agentCostClient.notices(PAGE, SIZE)])
  const found = await Promise.all(costs.items.map((item) => agentCostClient.budget(item.request)))
  const next: Record<number, BudgetStatus> = {}
  const text: Record<number, string> = {}
  found.forEach((budget, index) => {
    const request = costs.items[index]?.request
    if (request === undefined) return
    next[request] = budget
    text[request] = budget.amount_eur ?? ''
  })
  budgets.value = next
  drafts.value = text
  failed.value = {}
  const readOnly = !roles.roles.includes('hosting-engineer') && !roles.roles.includes('maintainer')
  return { readOnly, costs, notices: notices.items }
}

async function setBudget(request: number): Promise<void> {
  failed.value = { ...failed.value, [request]: false }
  try {
    const status = await agentCostClient.setBudget(request, (drafts.value[request] ?? '').trim())
    budgets.value = { ...budgets.value, [request]: status }
  } catch {
    failed.value = { ...failed.value, [request]: true }
  }
}
</script>

<template>
  <WorkScreenFrame
    screen-id="s-f25-18"
    title-key="agentRun.agentCosts.title"
    :load="load"
    empty-key="agentRun.agentCosts.empty"
    read-only-key="agentRun.agentCosts.readOnly"
    :is-empty="isEmpty"
  >
    <template #default="{ record, offline }">
      <div class="agent-costs">
        <section
          v-for="item in record.costs.items"
          :key="item.request"
          class="agent-costs__request"
          data-testid="request-costs"
          :data-request="item.request"
        >
          <h2>{{ t('agentRun.agentCosts.request', { request: item.request }) }}</h2>
          <p>
            <span>{{ t('agentRun.agentCosts.total') }}: </span>
            <strong data-testid="request-total">{{ euros(item.total_eur) }}</strong>
          </p>
          <ul class="agent-costs__list">
            <li
              v-for="kind in item.kinds"
              :key="kind.work_kind"
              data-testid="kind-cost"
              :data-kind="kind.work_kind"
            >
              {{ kind.work_kind }}: {{ t('agentRun.agentCosts.runs', { runs: kind.runs }) }}, {{ euros(kind.cost_eur) }}
            </li>
          </ul>
          <p
            v-if="budgets[item.request]"
            data-testid="budget-state"
            :data-state="budgets[item.request]?.state"
          >
            {{ stateText(item.request) }}
          </p>
          <form
            v-if="!record.readOnly"
            class="agent-costs__budget"
            @submit.prevent="setBudget(item.request)"
          >
            <FormField
              :id="`budget-${item.request}`"
              :label="t('agentRun.agentCosts.budgetLabel')"
            >
              <template #default="{ id }">
                <input
                  :id="id"
                  v-model="drafts[item.request]"
                  type="text"
                  inputmode="decimal"
                  data-testid="budget-input"
                  :disabled="offline"
                >
              </template>
            </FormField>
            <button
              type="submit"
              data-testid="set-budget"
              :disabled="offline || !(drafts[item.request] ?? '').trim()"
            >
              {{ t('agentRun.agentCosts.setBudget') }}
            </button>
            <ErrorMessage
              v-if="failed[item.request]"
              data-testid="action-error"
              :title="t('agentRun.agentCosts.setFailed')"
              :why="t('agentRun.agentCosts.setFailedWhy')"
            />
          </form>
        </section>
        <section
          v-if="record.notices.length > 0"
          aria-labelledby="agent-costs-notices"
        >
          <h2 id="agent-costs-notices">
            {{ t('agentRun.agentCosts.notices') }}
          </h2>
          <ul class="agent-costs__list">
            <li
              v-for="(notice, index) in record.notices"
              :key="index"
              data-testid="budget-notice"
              :data-kind="notice.kind"
            >
              {{ noticeText(notice) }}
            </li>
          </ul>
        </section>
      </div>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.agent-costs { display: flex; flex-direction: column; gap: var(--space-4); }
.agent-costs__request { display: flex; flex-direction: column; gap: var(--space-2); padding: var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
h2 { margin: 0; font-size: 1rem; }
p { margin: 0; }
.agent-costs__list { margin: 0; padding-left: 1.25rem; display: flex; flex-direction: column; gap: var(--space-1); }
.agent-costs__budget { display: flex; flex-wrap: wrap; align-items: flex-end; gap: var(--space-3); }
</style>

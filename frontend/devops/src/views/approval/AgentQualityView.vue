<script setup lang="ts">
import { computed, inject, ref } from 'vue'

import { agentQualityClient } from '@/api/agentRun/agentQualityClient'
import type { KpiFigure, QualityReport } from '@/api/agentRun/agentQualityTypes'
import { i18nKey } from '@/i18n/createDevopsI18n'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

interface QualityRecord extends QualityReport {
  readOnly: boolean
}

const DAY_MS = 86_400_000
const i18n = inject(i18nKey)
const t = (key: string, params?: Record<string, string | number>): string =>
  i18n ? i18n.t(`approval.agentQuality.${key}`, params) : `approval.agentQuality.${key}`

const today = new Date()
const draftTo = ref(today.toISOString().slice(0, 10))
const draftFrom = ref(new Date(today.getTime() - 30 * DAY_MS).toISOString().slice(0, 10))
const appliedFrom = ref(draftFrom.value)
const appliedTo = ref(draftTo.value)
const reloads = ref(0)
const frameKey = computed(() => `${appliedFrom.value}|${appliedTo.value}|${reloads.value}`)

async function load(): Promise<QualityRecord> {
  const report = await agentQualityClient.report(`${appliedFrom.value}T00:00:00Z`, `${appliedTo.value}T23:59:59Z`)
  return { ...report, readOnly: true }
}

function isEmpty(record: QualityRecord): boolean {
  return !record.enough
}

function apply(): void {
  appliedFrom.value = draftFrom.value
  appliedTo.value = draftTo.value
  reloads.value += 1
}

function figureText(figure: KpiFigure): string {
  return figure.value === null ? t('notComputed') : `${figure.value} ${figure.unit}`
}
</script>

<template>
  <WorkScreenFrame
    :key="frameKey"
    screen-id="s-f25-19"
    title-key="approval.agentQuality.title"
    empty-key="approval.agentQuality.empty"
    read-only-key="approval.agentQuality.readOnly"
    :load="load"
    :is-empty="isEmpty"
  >
    <template #empty="{ record }">
      <p
        v-if="record?.message"
        class="quality__message"
      >
        {{ record.message }}
      </p>
      <div class="quality__period">
        <label>
          {{ t('from') }}
          <input
            v-model="draftFrom"
            type="date"
            data-testid="period-from"
          >
        </label>
        <label>
          {{ t('to') }}
          <input
            v-model="draftTo"
            type="date"
            data-testid="period-to"
          >
        </label>
        <button
          type="button"
          data-testid="apply-period"
          @click="apply"
        >
          {{ t('apply') }}
        </button>
      </div>
    </template>
    <template #default="{ record, offline }">
      <div class="quality">
        <div class="quality__period">
          <label>
            {{ t('from') }}
            <input
              v-model="draftFrom"
              type="date"
              data-testid="period-from"
            >
          </label>
          <label>
            {{ t('to') }}
            <input
              v-model="draftTo"
              type="date"
              data-testid="period-to"
            >
          </label>
          <button
            type="button"
            data-testid="apply-period"
            :disabled="offline"
            @click="apply"
          >
            {{ t('apply') }}
          </button>
        </div>
        <p
          v-if="record.message"
          class="quality__message"
        >
          {{ record.message }}
        </p>
        <section>
          <h2>{{ t('overall') }}</h2>
          <ul class="quality__figures">
            <li
              v-for="figure in record.overall"
              :key="figure.name"
              data-testid="kpi-figure"
              :data-name="figure.name"
            >
              <span class="quality__name">{{ t(`kpi.${figure.name}`) }}</span>
              <strong>{{ figureText(figure) }}</strong>
              <small
                v-if="!figure.enough"
                data-testid="few-runs"
              >{{ t('fewRuns', { sample_size: figure.sample_size }) }}</small>
            </li>
          </ul>
        </section>
        <section>
          <h2>{{ t('perKind') }}</h2>
          <article
            v-for="kind in record.per_kind"
            :key="kind.kind"
            class="quality__kind"
            data-testid="kind-quality"
            :data-kind="kind.kind"
          >
            <h3>{{ kind.kind }}</h3>
            <p>{{ t('runCount', { run_count: kind.run_count }) }}</p>
            <p
              v-if="kind.message"
              data-testid="kind-message"
            >
              {{ kind.message }}
            </p>
            <ul class="quality__figures">
              <li
                v-for="figure in kind.figures"
                :key="figure.name"
              >
                <span class="quality__name">{{ t(`kpi.${figure.name}`) }}</span>
                <strong>{{ figureText(figure) }}</strong>
                <small
                  v-if="!figure.enough"
                  data-testid="few-runs"
                >{{ t('fewRuns', { sample_size: figure.sample_size }) }}</small>
              </li>
            </ul>
          </article>
        </section>
      </div>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.quality { display: flex; flex-direction: column; gap: var(--space-4); }
.quality__period { display: flex; flex-wrap: wrap; align-items: flex-end; gap: var(--space-3); }
.quality__figures { display: grid; grid-template-columns: repeat(auto-fill, minmax(14rem, 1fr)); gap: var(--space-3); margin: 0; padding: 0; list-style: none; }
.quality__figures li { display: flex; flex-direction: column; gap: var(--space-1); padding: var(--space-3); border: 1px solid var(--color-border); border-radius: var(--radius-field); }
.quality__name { color: var(--color-text-muted); }
.quality__kind { display: flex; flex-direction: column; gap: var(--space-2); }
.quality__message { margin: 0; color: var(--color-text-muted); }
</style>

<script setup lang="ts">
import { computed, inject, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vue-router'

import { createIntakeClient } from '@/api/intake/intakeClient'
import { IntakeError } from '@/api/intake/intakeError'
import EmptyState from '@/components/shared/EmptyState.vue'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import LoadProgress from '@/components/shared/LoadProgress.vue'
import OfflineBanner from '@/components/shared/OfflineBanner.vue'
import PlaceholderRows from '@/components/shared/PlaceholderRows.vue'
import StateBadge from '@/components/shared/StateBadge.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useLoadProgress } from '@/network/useLoadProgress'
import { useOnline } from '@/network/useOnline'

type Tone = 'neutral' | 'success' | 'warning' | 'error'
type Status = 'loading' | 'ready' | 'empty' | 'error'

/** The USER ticket as the read API answers it: the ticket with its USER feature and its triage (E-F25-02, E-F25-03, E-F25-11). */
interface UserTicketView {
  issue: number
  label: string
  title: string
  state: string
  feature: { issue: number; label: string; title: string; state: string; reporters: number }
  triage: { severity: string; priority: number; state: string }
  reporter: string
  reporter_url: string
}

const FEATURE_NEXT: Record<string, string[]> = { active: [] }
const TICKET_NEXT: Record<string, string[]> = { open: ['late', 'flagged'], late: ['open'], flagged: ['open'] }
const TRIAGE_NEXT: Record<string, string[]> = { acknowledged: ['resolved', 'late'], late: ['resolved'], resolved: [] }
const TONES: Record<string, Tone> = {
  active: 'success',
  open: 'success',
  acknowledged: 'success',
  resolved: 'neutral',
  late: 'warning',
  flagged: 'error',
}

const i18n = inject(i18nKey)
const t = (key: string, params?: Record<string, string | number>): string => (i18n ? i18n.t(key, params) : key)

const route = useRoute()
const client = createIntakeClient({ baseUrl: '', retryDelayMs: 300 })
const { online } = useOnline()
const { slow, start, stop } = useLoadProgress(1000)

const status = ref<Status>('loading')
const ticket = ref<UserTicketView | null>(null)
const failure = ref<IntakeError | null>(null)

const filedIssue = computed<number | null>(() => {
  const id = route.params.id
  return typeof id === 'string' && id !== '' ? Number(id) : null
})
const readOnly = computed(() => filedIssue.value !== null)
const triageFinal = computed(() => ticket.value !== null && (TRIAGE_NEXT[ticket.value.triage.state] ?? []).length === 0)

const problem = computed(() => failure.value?.problem ?? null)
const errorTitle = computed(() =>
  problem.value?.title ? t(problem.value.title) : t('userTicket.error.unavailable'),
)
const errorWhy = computed(() =>
  problem.value?.detail ? t(problem.value.detail) : t('userTicket.error.unavailableWhy'),
)
const errorAction = computed(() =>
  typeof problem.value?.action === 'string' ? t(problem.value.action) : t('userTicket.error.retry'),
)
const errorReference = computed(() => {
  const reference = problem.value?.reference ?? problem.value?.code
  return typeof reference === 'string' ? reference : undefined
})
const showError = computed(() => status.value === 'error' && failure.value?.kind !== 'offline')

function stateLabel(state: string): string {
  return t(`userTicket.state.${state}`)
}

function tone(state: string): Tone {
  return TONES[state] ?? 'neutral'
}

function severityLabel(severity: string): string {
  return t(`userTicket.severityValue.${severity}`)
}

async function load(): Promise<void> {
  status.value = 'loading'
  failure.value = null
  start()
  try {
    const answer =
      filedIssue.value === null ? await client.getUserTicketDraft() : await client.getUserTicket(filedIssue.value)
    ticket.value = answer as unknown as UserTicketView
    status.value = 'ready'
  } catch (error) {
    if (error instanceof IntakeError && error.kind === 'refused' && error.status === 404) {
      ticket.value = null
      status.value = 'empty'
    } else {
      failure.value = error instanceof IntakeError ? error : new IntakeError('unavailable')
      status.value = 'error'
    }
  } finally {
    stop()
  }
}

onMounted(load)
watch(() => route.params.id, load)
</script>

<template>
  <div class="user-ticket">
    <h1>{{ t('userTicket.title') }}</h1>

    <OfflineBanner
      v-if="!online"
      :title="t('userTicket.offline')"
      :message="t('userTicket.offlineMessage')"
    />
    <p
      v-if="readOnly"
      class="user-ticket__read-only"
    >
      {{ t('userTicket.readOnly') }}
    </p>

    <LoadProgress
      v-if="status === 'loading' && slow"
      :label="t('userTicket.loading')"
    />

    <ErrorMessage
      v-if="showError"
      :title="errorTitle"
      :why="errorWhy"
      :action-label="errorAction"
      :reference="errorReference"
      :reference-label="t('userTicket.error.reference')"
      @action="load"
    />

    <EmptyState
      v-if="status === 'empty'"
      :title="t('userTicket.empty')"
      :message="t('userTicket.emptyMessage')"
    />

    <div
      v-if="status === 'loading' || status === 'ready'"
      class="user-ticket__panels"
    >
      <section
        class="user-ticket__panel"
        aria-labelledby="user-ticket-feature"
      >
        <h2 id="user-ticket-feature">
          {{ t('userTicket.feature') }}
        </h2>
        <PlaceholderRows
          v-if="!ticket || status === 'loading'"
          :count="3"
        />
        <template v-else>
          <p>{{ `#${ticket.feature.issue} ${ticket.feature.title}` }}</p>
          <p class="user-ticket__caption">
            {{ t('userTicket.labels') }}
          </p>
          <p><StateBadge :label="ticket.feature.label" /></p>
          <p>
            <StateBadge
              :label="stateLabel(ticket.feature.state)"
              :tone="tone(ticket.feature.state)"
            />
          </p>
          <p
            v-if="(FEATURE_NEXT[ticket.feature.state] ?? []).length === 0"
            class="user-ticket__caption"
          >
            {{ t('userTicket.noOtherState') }}
          </p>
          <p class="user-ticket__caption">
            {{ t('userTicket.reporters') }}: {{ ticket.feature.reporters }}
          </p>
        </template>
      </section>

      <section
        class="user-ticket__panel"
        aria-labelledby="user-ticket-ticket"
      >
        <h2 id="user-ticket-ticket">
          {{ t('userTicket.ticket') }}
        </h2>
        <PlaceholderRows
          v-if="!ticket || status === 'loading'"
          :count="3"
        />
        <template v-else>
          <p>{{ `#${ticket.issue} ${ticket.title}` }}</p>
          <p class="user-ticket__caption">
            {{ t('userTicket.labels') }}
          </p>
          <p><StateBadge :label="ticket.label" /></p>
          <p>
            <StateBadge
              :label="stateLabel(ticket.state)"
              :tone="tone(ticket.state)"
            />
          </p>
          <p
            v-if="(TICKET_NEXT[ticket.state] ?? []).length > 0"
            class="user-ticket__caption"
          >
            {{ t('userTicket.nextStates') }}
          </p>
          <p class="user-ticket__next">
            <StateBadge
              v-for="next in TICKET_NEXT[ticket.state] ?? []"
              :key="next"
              :label="stateLabel(next)"
            />
          </p>
          <a
            :href="ticket.reporter_url"
            rel="noopener noreferrer"
          >{{ t('userTicket.reporter', { name: ticket.reporter }) }}</a>
        </template>
      </section>

      <section
        class="user-ticket__panel"
        aria-labelledby="user-ticket-triage"
      >
        <h2 id="user-ticket-triage">
          {{ t('userTicket.triage') }}
        </h2>
        <PlaceholderRows
          v-if="!ticket || status === 'loading'"
          :count="2"
        />
        <template v-else>
          <p>
            <StateBadge
              :label="stateLabel(ticket.triage.state)"
              :tone="tone(ticket.triage.state)"
            />
          </p>
          <p class="user-ticket__caption">
            {{ t('userTicket.severity') }}: {{ severityLabel(ticket.triage.severity) }}
          </p>
          <p class="user-ticket__caption">
            {{ t('userTicket.priority') }}: {{ ticket.triage.priority }}
          </p>
          <p
            v-if="(TRIAGE_NEXT[ticket.triage.state] ?? []).length > 0"
            class="user-ticket__caption"
          >
            {{ t('userTicket.nextStates') }}
          </p>
          <p class="user-ticket__next">
            <StateBadge
              v-for="next in TRIAGE_NEXT[ticket.triage.state] ?? []"
              :key="next"
              :label="stateLabel(next)"
            />
          </p>
          <p v-if="triageFinal">
            {{ t('userTicket.triageFinal', { state: stateLabel(ticket.triage.state) }) }}
          </p>
        </template>
      </section>
    </div>

    <p v-if="status === 'ready'">
      <button
        type="button"
        :disabled="!online || readOnly"
        @click="load"
      >
        {{ t('userTicket.refresh') }}
      </button>
    </p>
  </div>
</template>

<style scoped>
.user-ticket { display: flex; flex-direction: column; gap: var(--space-3); }
.user-ticket h1 { margin: 0; font-size: 1.5rem; }
.user-ticket__read-only { margin: 0; color: var(--color-text-muted); }
.user-ticket__panels { display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--space-4); }
.user-ticket__panel { display: flex; flex-direction: column; gap: var(--space-2); padding: var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-panel); background: var(--color-surface); }
.user-ticket__panel h2 { margin: 0; font-size: 1.125rem; }
.user-ticket__panel p { margin: 0; }
.user-ticket__caption { color: var(--color-text-muted); font-size: 0.875rem; }
.user-ticket__next { display: flex; gap: var(--space-2); flex-wrap: wrap; }
@media (max-width: 720px) { .user-ticket__panels { grid-template-columns: 1fr; } }
</style>

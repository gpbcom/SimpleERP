<script setup lang="ts">
import { computed, inject } from 'vue'
import { useRoute } from 'vue-router'

import { createWorkClient } from '@/api/work/workClient'
import type { AgentTicket, SpecsFeature } from '@/api/work/workTypes'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { boardStatusOf } from '@/work/boardStatus'
import StateBadge from '@/components/shared/StateBadge.vue'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

const REPOSITORY_URL = 'https://github.com/gpbcom/SimpleERP'

const route = useRoute()
const i18n = inject(i18nKey)
const client = createWorkClient()
const featureId = computed(() => String(route.params.id))

function t(key: string): string {
  return i18n ? i18n.t(key) : key
}

function load(): Promise<SpecsFeature | null> {
  return client.getRecord('specs-features', featureId.value)
}

function issueUrl(issue: string): string {
  return `${REPOSITORY_URL}/issues/${issue}`
}

function statusOf(item: { approvalLabel: boolean; boardStatus: 'Backlog' | 'Ready' }): 'Backlog' | 'Ready' {
  return boardStatusOf(item)
}

function stateLabel(item: AgentTicket | SpecsFeature): string {
  return t(`work.specsFeature.state.${item.state}`)
}
</script>

<template>
  <WorkScreenFrame
    screen-id="s-f25-07"
    title-key="work.specsFeature.title"
    empty-key="work.specsFeature.empty"
    read-only-key="work.specsFeature.readOnly"
    :load="load"
  >
    <template #default="{ record }">
      <article class="specs-feature">
        <header class="specs-feature__head">
          <h2 class="specs-feature__name">
            {{ record.title }}
          </h2>
          <StateBadge
            :state="record.state"
            :label="stateLabel(record)"
          />
          <span
            data-testid="approval-label"
            :data-on="String(record.approvalLabel)"
          >{{ t(record.approvalLabel ? 'work.specsFeature.labelOn' : 'work.specsFeature.labelOff') }}</span>
          <span
            data-testid="board-status"
            :data-status="statusOf(record)"
          >{{ t(`work.specsFeature.board.${statusOf(record)}`) }}</span>
        </header>
        <dl class="specs-feature__facts">
          <dt>{{ t('work.specsFeature.issue') }}</dt>
          <dd>
            <a
              :href="issueUrl(record.issue)"
              target="_blank"
              rel="noopener noreferrer"
            >#{{ record.issue }}</a>
          </dd>
          <dt>{{ t('work.specsFeature.specPullRequest') }}</dt>
          <dd>
            <a :href="`/agent-pull-requests/${record.specPullRequest.id}`">#{{ record.specPullRequest.number }}</a>
          </dd>
        </dl>
        <p class="specs-feature__hint">
          {{ t('work.specsFeature.removeOnGithub') }}
        </p>
        <h3>{{ t('work.specsFeature.tickets') }}</h3>
        <ul class="specs-feature__tickets">
          <li
            v-for="ticket in record.tickets"
            :key="ticket.id"
            class="specs-feature__ticket"
          >
            <span class="specs-feature__ticket-title">{{ ticket.title }}</span>
            <StateBadge
              :state="ticket.state"
              :label="stateLabel(ticket)"
            />
            <span
              data-testid="approval-label"
              :data-on="String(ticket.approvalLabel)"
            >{{ t(ticket.approvalLabel ? 'work.specsFeature.labelOn' : 'work.specsFeature.labelOff') }}</span>
            <span
              data-testid="board-status"
              :data-status="statusOf(ticket)"
            >{{ t(`work.specsFeature.board.${statusOf(ticket)}`) }}</span>
            <a
              v-for="link in ticket.links"
              :key="link.url"
              :href="link.url"
              target="_blank"
              rel="noopener noreferrer"
            >{{ link.label }}</a>
          </li>
        </ul>
      </article>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.specs-feature { display: flex; flex-direction: column; gap: var(--space-3); }
.specs-feature__head, .specs-feature__ticket { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-3); }
.specs-feature__name { margin: 0; font-size: 1.125rem; }
.specs-feature__facts { display: grid; grid-template-columns: max-content 1fr; gap: var(--space-2) var(--space-4); margin: 0; }
.specs-feature__facts dd { margin: 0; }
.specs-feature__hint { margin: 0; color: var(--color-text-muted); }
.specs-feature__tickets { display: flex; flex-direction: column; gap: var(--space-3); margin: 0; padding: 0; list-style: none; }
.specs-feature__ticket { padding: var(--space-3); border: 1px solid var(--color-border); border-radius: var(--radius-field); }
</style>

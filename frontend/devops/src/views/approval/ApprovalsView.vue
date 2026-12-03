<script setup lang="ts">
import { computed, inject, ref } from 'vue'
import { useRoute } from 'vue-router'

import { approvalClient } from '@/api/approval/approvalClient'
import type { WaitingTicket } from '@/api/approval/approvalTypes'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import StateBadge from '@/components/shared/StateBadge.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useCurrentRolesStore } from '@/stores/currentRoles/currentRoles'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

interface Queue {
  items: WaitingTicket[]
  readOnly: boolean
}

const route = useRoute()
const roles = useCurrentRolesStore()
const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(`approval.approvals.${key}`) : `approval.approvals.${key}`)

const answers = ref<Record<string, WaitingTicket>>({})
const busy = ref(false)
const failed = ref(false)

const current = computed(() => {
  const ticket = route.query.ticket
  return typeof ticket === 'string' ? ticket : null
})

async function load(): Promise<Queue> {
  await roles.load()
  const queue = await approvalClient.waiting()
  answers.value = {}
  failed.value = false
  return { items: queue.items, readOnly: !roles.roles.includes('maintainer') }
}

function isEmpty(queue: Queue): boolean {
  return queue.items.length === 0
}

function shownOf(item: WaitingTicket): WaitingTicket {
  return answers.value[item.id] ?? item
}

function checksOf(item: WaitingTicket): string {
  return item.specChecks?.state ?? 'none'
}

function canApprove(item: WaitingTicket): boolean {
  return item.specChecks?.state === 'passed'
}

function isOpen(item: WaitingTicket): boolean {
  return !item.declined && !item.approvalLabel
}

async function answer(item: WaitingTicket, action: 'approve' | 'refuse'): Promise<void> {
  busy.value = true
  failed.value = false
  try {
    const result = action === 'approve' ? await approvalClient.approve(item.id) : await approvalClient.refuse(item.id)
    answers.value = { ...answers.value, [item.id]: result }
  } catch {
    failed.value = true
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <WorkScreenFrame
    screen-id="s-f25-12"
    title-key="approval.approvals.title"
    empty-key="approval.approvals.empty"
    read-only-key="approval.approvals.readOnly"
    :load="load"
    :is-empty="isEmpty"
  >
    <template #default="{ record, offline }">
      <div class="approvals">
        <ErrorMessage
          v-if="failed"
          data-testid="action-error"
          :title="t('actionErrorTitle')"
          :why="t('actionErrorWhy')"
        />
        <ul class="approvals__list">
          <li
            v-for="item in record.items"
            :key="item.id"
            class="approvals__row"
            data-testid="waiting-ticket"
            :data-ticket="item.issue"
            :aria-current="current === item.issue ? 'true' : undefined"
          >
            <div class="approvals__head">
              <strong>{{ item.issue }}</strong>
              <span>{{ item.title }}</span>
              <StateBadge
                state="active"
                :label="t('approvalActive')"
              />
            </div>
            <p class="approvals__checks">
              {{ t('specChecks') }}:
              <span
                data-testid="spec-checks"
                :data-state="checksOf(item)"
              >{{ t(`checks.${checksOf(item)}`) }}</span>
            </p>
            <p
              v-if="answers[item.id]"
              class="approvals__board"
            >
              {{ t('boardStatus') }}:
              <span
                data-testid="board-status"
                :data-status="shownOf(item).boardStatus"
              >{{ shownOf(item).boardStatus }}</span>
            </p>
            <a
              v-if="shownOf(item).declined && shownOf(item).vote"
              data-testid="public-vote"
              :href="shownOf(item).vote?.url"
              rel="noopener"
            >{{ t('publicVote') }}</a>
            <div
              v-if="!record.readOnly && isOpen(shownOf(item))"
              class="approvals__actions"
            >
              <button
                type="button"
                data-testid="approve"
                :disabled="offline || busy || !canApprove(item)"
                @click="answer(item, 'approve')"
              >
                {{ t('approve') }}
              </button>
              <button
                type="button"
                data-testid="refuse"
                :disabled="offline || busy"
                @click="answer(item, 'refuse')"
              >
                {{ t('refuse') }}
              </button>
              <span
                v-if="!canApprove(item)"
                data-testid="checks-waiting"
              >{{ t('checksWaiting') }}</span>
            </div>
          </li>
        </ul>
      </div>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.approvals { display: flex; flex-direction: column; gap: var(--space-4); }
.approvals__list { display: flex; flex-direction: column; gap: var(--space-3); margin: 0; padding: 0; list-style: none; }
.approvals__row { display: flex; flex-direction: column; gap: var(--space-2); padding: var(--space-3) var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
.approvals__row[aria-current='true'] { border-color: var(--color-primary); }
.approvals__head { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-3); }
.approvals__checks, .approvals__board { margin: 0; }
.approvals__actions { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-2); }
</style>

<script setup lang="ts">
import { inject } from 'vue'
import { useRoute } from 'vue-router'

import { workClient } from '@/api/work/workClient'
import type { AgentTicket } from '@/api/work/workTypes'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { boardStatusOf } from '@/work/boardStatus'
import StateBadge from '@/components/shared/StateBadge.vue'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(key) : key)
const route = useRoute()

/** Read the PRODUCT ticket of the route, or null when it does not exist (S-F25-11). */
function load(): Promise<AgentTicket | null> {
  return workClient.getRecord('agent-tickets', String(route.params.id))
}
</script>

<template>
  <WorkScreenFrame
    screen-id="s-f25-11"
    title-key="work.productTicket.title"
    empty-key="work.productTicket.empty"
    read-only-key="work.productTicket.readOnly"
    :load="load"
  >
    <template #default="{ record, offline }">
      <article class="product-ticket">
        <header class="product-ticket__head">
          <h2 class="product-ticket__name">
            {{ record.title }}
          </h2>
          <StateBadge
            :state="record.state"
            :label="t('work.productTicket.active')"
          />
        </header>
        <dl class="product-ticket__fields">
          <dt>{{ t('work.productTicket.issue') }}</dt>
          <dd>#{{ record.issue }}</dd>
          <dt>{{ t('work.productTicket.family') }}</dt>
          <dd>{{ record.family }}</dd>
          <dt>{{ t('work.productTicket.approvalLabel') }}</dt>
          <dd
            data-testid="approval-label"
            :data-on="String(record.approvalLabel)"
          >
            {{ record.approvalLabel ? t('work.productTicket.labelOn') : t('work.productTicket.labelOff') }}
          </dd>
          <dt>{{ t('work.productTicket.boardStatus') }}</dt>
          <dd
            data-testid="board-status"
            :data-status="boardStatusOf(record)"
          >
            {{ boardStatusOf(record) === 'Backlog' ? t('work.productTicket.backlog') : t('work.productTicket.ready') }}
          </dd>
        </dl>
        <section>
          <h3 class="product-ticket__heading">
            {{ t('work.productTicket.links') }}
          </h3>
          <ul class="product-ticket__links">
            <li
              v-for="link in record.links"
              :key="link.url"
            >
              <a
                :href="link.url"
                target="_blank"
                rel="noopener noreferrer"
                :aria-disabled="offline ? 'true' : undefined"
                :tabindex="offline ? -1 : undefined"
              >{{ link.label }}</a>
            </li>
          </ul>
        </section>
        <p
          v-if="record.approvalLabel"
          class="product-ticket__approve"
        >
          {{ t('work.productTicket.approveOnGithub') }}
        </p>
        <section v-if="record.triage !== null">
          <h3 class="product-ticket__heading">
            {{ t('work.productTicket.triage') }}
          </h3>
          <dl class="product-ticket__fields">
            <dt>{{ t('work.productTicket.severity') }}</dt>
            <dd>{{ record.triage.severity }}</dd>
            <dt>{{ t('work.productTicket.priority') }}</dt>
            <dd>{{ record.triage.priority }}</dd>
            <dt>{{ t('work.productTicket.targets') }}</dt>
            <dd>
              <span
                v-for="target in record.triage.targets"
                :key="target"
                class="product-ticket__target"
              >{{ target }}</span>
            </dd>
          </dl>
        </section>
      </article>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.product-ticket { display: flex; flex-direction: column; gap: var(--space-4); }
.product-ticket__head { display: flex; align-items: center; gap: var(--space-3); flex-wrap: wrap; }
.product-ticket__name { margin: 0; font-size: 1.125rem; }
.product-ticket__heading { margin: 0 0 var(--space-2); font-size: 1rem; }
.product-ticket__fields { display: grid; grid-template-columns: max-content 1fr; gap: var(--space-2) var(--space-4); margin: 0; }
.product-ticket__fields dt { color: var(--color-text-muted); }
.product-ticket__fields dd { margin: 0; }
.product-ticket__links { margin: 0; padding-left: var(--space-4); }
.product-ticket__links a { display: inline-block; min-height: 24px; line-height: 24px; }
.product-ticket__links a[aria-disabled='true'] { pointer-events: none; opacity: 0.5; }
.product-ticket__approve { margin: 0; color: var(--color-text-muted); }
.product-ticket__target { display: inline-block; margin-right: var(--space-2); }
</style>

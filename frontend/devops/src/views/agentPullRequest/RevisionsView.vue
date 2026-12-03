<script setup lang="ts">
import { inject, ref } from 'vue'

import { revisionClient } from '@/api/agentPullRequest/revisionClient'
import type { Revision } from '@/api/agentPullRequest/revisionTypes'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import StateBadge from '@/components/shared/StateBadge.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useCurrentRolesStore } from '@/stores/currentRoles/currentRoles'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

interface RevisionsRecord {
  items: Revision[]
  readOnly: boolean
}

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n
const roles = useCurrentRolesStore()
const replaced = ref<Record<string, Revision>>({})
const typed = ref<Record<string, string>>({})
const failed = ref<Record<string, boolean>>({})
const sending = ref<Record<string, boolean>>({})

async function load(): Promise<RevisionsRecord> {
  await roles.load()
  const page = await revisionClient.list()
  replaced.value = {}
  return { items: page.items, readOnly: !roles.roles.includes('maintainer') }
}

function isEmpty(record: RevisionsRecord): boolean {
  return record.items.length === 0
}

function current(revision: Revision): Revision {
  return replaced.value[revision.id] ?? revision
}

function checksOf(passed: boolean | null): string {
  if (passed === null) return 'running'
  return passed ? 'passed' : 'failed'
}

function canSend(revision: Revision): boolean {
  return (typed.value[revision.id] ?? '').trim() !== '' && !sending.value[revision.id]
}

async function send(revision: Revision): Promise<void> {
  const body = (typed.value[revision.id] ?? '').trim()
  if (body === '') return
  sending.value = { ...sending.value, [revision.id]: true }
  failed.value = { ...failed.value, [revision.id]: false }
  try {
    const answer = await revisionClient.comment(revision.id, body)
    replaced.value = { ...replaced.value, [revision.id]: answer }
    typed.value = { ...typed.value, [revision.id]: '' }
  } catch {
    failed.value = { ...failed.value, [revision.id]: true }
  } finally {
    sending.value = { ...sending.value, [revision.id]: false }
  }
}
</script>

<template>
  <WorkScreenFrame
    screen-id="s-f25-13"
    title-key="agentPullRequest.revisions.title"
    :load="load"
    empty-key="agentPullRequest.revisions.empty"
    read-only-key="agentPullRequest.revisions.readOnly"
    :is-empty="isEmpty"
  >
    <template #default="{ record, offline }">
      <div class="revisions">
        <article
          v-for="source in record.items"
          :key="source.id"
          class="revisions__item"
          data-testid="revision"
          :data-revision="source.id"
        >
          <header class="revisions__head">
            <a
              :href="current(source).pullRequest.url"
              target="_blank"
              rel="noopener noreferrer"
            >#{{ current(source).pullRequest.number }}</a>
            <span>{{ current(source).pullRequest.repository }}</span>
            <StateBadge
              :label="t(`agentPullRequest.revisions.state.${current(source).pullRequest.state}`)"
              :state="current(source).pullRequest.state"
            />
          </header>
          <p
            v-if="current(source).handedOver"
            class="revisions__handed"
            data-testid="handed-over"
          >
            {{ t('agentPullRequest.revisions.handedOver') }}
          </p>
          <section>
            <h2>{{ t('agentPullRequest.revisions.comments') }}</h2>
            <ul>
              <li
                v-for="comment in current(source).comments"
                :key="comment.id"
                data-testid="revision-comment"
              >
                <strong>{{ comment.author }}</strong>
                <time :datetime="comment.at">{{ comment.at }}</time>
                <p>{{ comment.body }}</p>
              </li>
            </ul>
          </section>
          <section>
            <h2>{{ t('agentPullRequest.revisions.rounds') }}</h2>
            <ul>
              <li
                v-for="round in current(source).rounds"
                :key="round.round"
                data-testid="revision-round"
                :data-checks="checksOf(round.checksPassed)"
              >
                {{ t('agentPullRequest.revisions.round', { round: round.round }) }}:
                {{ t(`agentPullRequest.revisions.checks.${checksOf(round.checksPassed)}`) }}
              </li>
            </ul>
          </section>
          <form
            v-if="!record.readOnly && current(source).pullRequest.state !== 'declined'"
            class="revisions__form"
            @submit.prevent="send(source)"
          >
            <label :for="`comment-${source.id}`">{{ t('agentPullRequest.revisions.comment') }}</label>
            <textarea
              :id="`comment-${source.id}`"
              v-model="typed[source.id]"
              data-testid="comment-input"
              rows="3"
              :disabled="offline"
            />
            <ErrorMessage
              v-if="failed[source.id]"
              data-testid="action-error"
              :title="t('agentPullRequest.revisions.errorTitle')"
              :why="t('agentPullRequest.revisions.errorWhy')"
            />
            <button
              type="submit"
              data-testid="send-comment"
              :disabled="offline || !canSend(source)"
            >
              {{ t('agentPullRequest.revisions.send') }}
            </button>
          </form>
        </article>
      </div>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.revisions { display: flex; flex-direction: column; gap: var(--space-4); }
.revisions__item { display: flex; flex-direction: column; gap: var(--space-3); padding: var(--space-4); border: 1px solid var(--color-border); border-radius: var(--radius-panel); }
.revisions__head { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-3); }
.revisions__handed { margin: 0; color: var(--color-warning); font-weight: 600; }
.revisions__form { display: flex; flex-direction: column; gap: var(--space-2); align-items: flex-start; }
.revisions__form textarea { width: 100%; }
h2 { margin: 0 0 var(--space-2); font-size: 1rem; }
ul { margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: var(--space-2); }
p { margin: 0; overflow-wrap: anywhere; }
</style>

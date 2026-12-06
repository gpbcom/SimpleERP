<script setup lang="ts">
import { computed, inject, ref } from 'vue'
import { useRoute } from 'vue-router'

import { agentRightClient } from '@/api/agentRun/agentRightClient'
import { AGENT_PERMISSIONS } from '@/api/agentRun/agentRightTypes'
import type { AgentPermission, AgentRight, AuditEntry, AuditKind } from '@/api/agentRun/agentRightTypes'
import StateBadge from '@/components/shared/StateBadge.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useOnline } from '@/network/useOnline'
import { useCurrentRolesStore } from '@/stores/currentRoles/currentRoles'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

import AgentRightsEditor from './AgentRightsEditor.vue'

interface RightsRecord {
  rights: AgentRight[]
  readOnly: boolean
}

const PAGE_SIZE = 50
const KINDS: AuditKind[] = ['run-recorded', 'read', 'write', 'right-changed', 'right-refused']

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n
const route = useRoute()
const roles = useCurrentRolesStore()
const { online } = useOnline()
const repository = ref('gpbcom/SimpleERP')
const granted = ref<Record<string, boolean>>({})
const saved = ref<Record<string, boolean>>({})
const refused = ref<Record<string, boolean>>({})
const saving = ref(false)
const entries = ref<AuditEntry[]>([])
const total = ref(0)
const offset = ref(0)
const kind = ref<AuditKind | ''>('')

const runId = computed(() => {
  const value = route.query.run
  const first = Array.isArray(value) ? value[0] : value
  return typeof first === 'string' && first !== '' ? first : undefined
})
const hasNext = computed(() => offset.value + PAGE_SIZE < total.value)

async function loadAudit(next: number): Promise<void> {
  const page = await agentRightClient.audit({
    offset: next,
    limit: PAGE_SIZE,
    ...(kind.value === '' ? {} : { kind: kind.value }),
    ...(runId.value === undefined ? {} : { runId: runId.value }),
  })
  entries.value = page.entries
  total.value = page.total
  offset.value = page.offset
}

async function load(): Promise<RightsRecord> {
  await roles.load()
  const rights = await agentRightClient.rights(repository.value)
  const state: Record<string, boolean> = {}
  for (const permission of AGENT_PERMISSIONS) {
    state[permission] = rights.find((right) => right.permission === permission)?.granted === true
  }
  granted.value = { ...state }
  saved.value = { ...state }
  refused.value = {}
  kind.value = ''
  await loadAudit(0)
  return { rights, readOnly: !roles.roles.includes('hosting-engineer') }
}

function isEmpty(record: RightsRecord): boolean {
  return record.rights.length === 0
}

function toggle(permission: AgentPermission, value: boolean): void {
  granted.value = { ...granted.value, [permission]: value }
  refused.value = { ...refused.value, [permission]: false }
}

function setRepository(value: string): void {
  repository.value = value
}

async function save(): Promise<void> {
  saving.value = true
  try {
    for (const permission of AGENT_PERMISSIONS) {
      const wanted = granted.value[permission] === true
      if (wanted === (saved.value[permission] === true)) continue
      try {
        const answer = await agentRightClient.change({
          repository: repository.value,
          permission,
          action: wanted ? 'grant' : 'revoke',
          actor: 'hosting-engineer',
        })
        saved.value = { ...saved.value, [permission]: answer.granted }
        granted.value = { ...granted.value, [permission]: answer.granted }
      } catch {
        granted.value = { ...granted.value, [permission]: saved.value[permission] === true }
        refused.value = { ...refused.value, [permission]: true }
      }
    }
  } finally {
    saving.value = false
  }
}

async function changeKind(event: Event): Promise<void> {
  kind.value = (event.target as HTMLSelectElement).value as AuditKind | ''
  await loadAudit(0)
}

async function next(): Promise<void> {
  await loadAudit(offset.value + PAGE_SIZE)
}
</script>

<template>
  <WorkScreenFrame
    :key="repository"
    screen-id="s-f25-17"
    title-key="agentRun.agentRights.title"
    :load="load"
    empty-key="agentRun.agentRights.empty"
    read-only-key="agentRun.agentRights.readOnly"
    :is-empty="isEmpty"
  >
    <template #empty="{ record }">
      <AgentRightsEditor
        :repository="repository"
        :granted="granted"
        :refused="refused"
        :read-only="record?.readOnly ?? true"
        :offline="!online"
        :saving="saving"
        @update:repository="setRepository"
        @toggle="toggle"
        @save="save"
      />
    </template>
    <template #default="{ record, offline }">
      <div class="rights-screen">
        <p
          v-if="runId !== undefined"
          class="rights-screen__run"
          data-testid="agent-run"
        >
          <span>{{ t('agentRun.agentRights.run.label') }} {{ runId }}</span>
          <StateBadge
            :label="t('work.states.recorded')"
            state="recorded"
          />
        </p>
        <AgentRightsEditor
          :repository="repository"
          :granted="granted"
          :refused="refused"
          :read-only="record.readOnly"
          :offline="offline"
          :saving="saving"
          @update:repository="setRepository"
          @toggle="toggle"
          @save="save"
        />
        <section class="rights-screen__audit">
          <h2>{{ t('agentRun.agentRights.audit.title') }}</h2>
          <label class="rights-screen__kind">
            <span>{{ t('agentRun.agentRights.audit.kind') }}</span>
            <select
              data-testid="audit-kind"
              :value="kind"
              :disabled="offline"
              @change="changeKind"
            >
              <option value="">{{ t('agentRun.agentRights.audit.all') }}</option>
              <option
                v-for="option in KINDS"
                :key="option"
                :value="option"
              >{{ t(`agentRun.agentRights.audit.kinds.${option}`) }}</option>
            </select>
          </label>
          <ul class="rights-screen__entries">
            <li
              v-for="entry in entries"
              :key="entry.entry_id"
              data-testid="audit-entry"
              :data-kind="entry.kind"
              :data-decision="entry.decision"
            >
              <time :datetime="entry.at">{{ entry.at }}</time>
              <span>{{ t(`agentRun.agentRights.audit.kinds.${entry.kind}`) }}</span>
              <span>{{ t(`agentRun.agentRights.audit.decision.${entry.decision}`) }}</span>
              <span v-if="entry.subject">{{ entry.subject }}</span>
              <span v-if="entry.run_id">{{ entry.run_id }}</span>
            </li>
          </ul>
          <button
            v-if="hasNext"
            type="button"
            data-testid="audit-next"
            :disabled="offline"
            @click="next"
          >
            {{ t('agentRun.agentRights.audit.next') }}
          </button>
        </section>
      </div>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.rights-screen { display: flex; flex-direction: column; gap: var(--space-4); }
.rights-screen__run { margin: 0; display: flex; align-items: center; gap: var(--space-3); }
.rights-screen__audit { display: flex; flex-direction: column; gap: var(--space-3); align-items: flex-start; }
.rights-screen__kind { display: flex; flex-direction: column; gap: var(--space-1); }
.rights-screen__entries { margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: var(--space-2); }
.rights-screen__entries li { display: flex; flex-wrap: wrap; gap: var(--space-3); }
h2 { margin: 0; font-size: 1rem; }
</style>

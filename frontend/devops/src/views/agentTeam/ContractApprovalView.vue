<script setup lang="ts">
import ErrorMessage from '@/components/ErrorMessage.vue'
import DesktopOnlyNotice from '@/views/agentTeam/shared/DesktopOnlyNotice.vue'
import LoadingPlaceholder from '@/views/agentTeam/shared/LoadingPlaceholder.vue'
import OfflineNotice from '@/views/agentTeam/shared/OfflineNotice.vue'

import ApprovalDetail from './contractApproval/ApprovalDetail.vue'
import ApprovalFooter from './contractApproval/ApprovalFooter.vue'
import ApprovalTable from './contractApproval/ApprovalTable.vue'
import { useContractApproval } from './contractApproval/useContractApproval'
import { useContractApprovalText } from './contractApproval/useContractApprovalText'

const t = useContractApprovalText()
const screen = useContractApproval()
</script>

<template>
  <section class="contract-approval">
    <h1>{{ t('title') }}</h1>
    <OfflineNotice :reload="screen.reload">
      <DesktopOnlyNotice>
        <LoadingPlaceholder v-if="screen.state.value === 'loading'" />
        <ErrorMessage
          v-else-if="screen.state.value === 'error'"
          :title="t('states.error')"
          :why="t('states.errorWhy')"
        />
        <p v-else-if="screen.state.value === 'empty'">
          {{ t('states.empty') }}
        </p>
        <template v-else-if="screen.selected.value">
          <p class="contract-approval__waiting">
            {{ t('waiting', { count: String(screen.contracts.value.length) }) }}
          </p>
          <ApprovalTable
            :contracts="screen.contracts.value"
            :selected-id="screen.selected.value.id"
            @select="screen.select"
          />
          <ApprovalDetail :contract="screen.selected.value" />
          <p
            v-if="screen.locked.value"
            class="contract-approval__note"
          >
            {{ t('states.readOnly') }}
          </p>
          <ErrorMessage
            v-if="screen.failure.value"
            :title="screen.failure.value.title"
            :why="screen.failure.value.why"
          />
          <ApprovalFooter
            v-model:comment="screen.comment.value"
            :contract-id="screen.selected.value.id"
            :version="screen.selected.value.version"
            :locked="screen.locked.value"
            :busy="screen.busy.value"
            @approve="screen.approve"
            @revise="screen.revise"
            @refuse="screen.refuse"
          />
        </template>
      </DesktopOnlyNotice>
    </OfflineNotice>
  </section>
</template>

<style scoped>
.contract-approval { display: flex; flex-direction: column; gap: var(--space-4); }
h1, p { margin: 0; }
.contract-approval__note, .contract-approval__waiting { color: var(--color-text-muted); }
</style>

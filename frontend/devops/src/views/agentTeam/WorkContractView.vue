<script setup lang="ts">
import { useRoute, useRouter } from 'vue-router'

import ErrorMessage from '@/components/ErrorMessage.vue'
import DesktopOnlyNotice from '@/views/agentTeam/shared/DesktopOnlyNotice.vue'
import LoadingPlaceholder from '@/views/agentTeam/shared/LoadingPlaceholder.vue'
import OfflineNotice from '@/views/agentTeam/shared/OfflineNotice.vue'

import ContractBody from './workContract/ContractBody.vue'
import ContractEmpty from './workContract/ContractEmpty.vue'
import ContractFooter from './workContract/ContractFooter.vue'
import { useWorkContract } from './workContract/useWorkContract'
import { useWorkContractText } from './workContract/useWorkContractText'

const route = useRoute()
const router = useRouter()
const t = useWorkContractText()
const screen = useWorkContract(String(route.params.contractId))

function approve(): void {
  void router.push({ name: 'agentTeamContractApproval' })
}
</script>

<template>
  <section class="work-contract">
    <h1>{{ t('title') }}</h1>
    <OfflineNotice :reload="screen.reload">
      <DesktopOnlyNotice>
        <LoadingPlaceholder v-if="screen.state.value === 'loading'" />
        <ErrorMessage
          v-else-if="screen.state.value === 'error'"
          :title="t('states.error')"
          :why="screen.reason.value || t('states.errorWhy')"
        />
        <ContractEmpty
          v-else-if="screen.state.value === 'empty'"
          :context="screen.context.value"
        />
        <template v-else-if="screen.item.value">
          <ErrorMessage
            v-if="screen.actionFailed.value"
            :title="t('states.actionFailed')"
          />
          <ContractBody :contract="screen.item.value" />
          <ContractFooter
            :study-note-url="screen.item.value.study_note_url"
            :final="screen.final.value"
            @revise="screen.revise"
            @approve="approve"
            @stop="screen.stop"
          />
        </template>
      </DesktopOnlyNotice>
    </OfflineNotice>
  </section>
</template>

<style scoped>
.work-contract { display: flex; flex-direction: column; gap: var(--space-4); }
h1 { margin: 0; }
</style>

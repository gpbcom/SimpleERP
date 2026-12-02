<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'

import ErrorMessage from '@/components/ErrorMessage.vue'

import DraftActions from './draftPullRequest/DraftActions.vue'
import DraftBody from './draftPullRequest/DraftBody.vue'
import DraftHeader from './draftPullRequest/DraftHeader.vue'
import OwnerCard from './draftPullRequest/OwnerCard.vue'
import { useDraftPullRequest } from './draftPullRequest/useDraftPullRequest'
import { useDraftText } from './draftPullRequest/useDraftText'
import DesktopOnlyNotice from './shared/DesktopOnlyNotice.vue'
import LoadingPlaceholder from './shared/LoadingPlaceholder.vue'

const route = useRoute()
const t = useDraftText()
const draft = useDraftPullRequest(String(route.params.runId))
const { screen } = draft

const loading = computed(() => !draft.ready.value || screen.state.value === 'loading')
const offline = computed(() => screen.state.value === 'offline')

const problemText = computed(() => {
  const problem = draft.problem.value
  const values = Object.fromEntries(Object.entries(problem?.values ?? {}).map(([name, value]) => [name, String(value)]))
  switch (problem?.code) {
    case 'draft_head_differs_from_verified_commit':
      return t('errors.headDiffers', values)
    case 'draft_section_missing':
      return t('errors.sectionMissing', values)
    default:
      return t('errors.generic', { code: problem?.code ?? '' })
  }
})
</script>

<template>
  <main class="draft-view">
    <LoadingPlaceholder v-if="loading" />
    <ErrorMessage
      v-else-if="screen.state.value === 'error'"
      :title="t('errors.title')"
      :why="problemText"
    />
    <template v-else>
      <p
        v-if="offline"
        role="status"
      >
        {{ t('states.offline') }}
      </p>
      <p v-if="!screen.item.value && !offline">
        {{ t('states.empty') }}
      </p>
      <template v-else-if="screen.item.value">
        <OwnerCard
          v-if="!draft.isMaintainer.value"
          :draft="screen.item.value"
          :offline="offline"
          :followed="draft.followed.value"
          :busy="draft.busy.value"
          :can-follow="draft.canAct.value"
          @follow="draft.follow"
        />
        <DesktopOnlyNotice v-else>
          <DraftHeader :draft="screen.item.value" />
          <DraftBody :draft="screen.item.value" />
          <DraftActions
            v-if="draft.canAct.value"
            v-model:comment="draft.comment.value"
            :draft="screen.item.value"
            :asking="draft.asking.value"
            :busy="draft.busy.value"
            :sent="draft.sent.value"
            @ask="draft.asking.value = true"
            @submit="draft.submitChanges"
          />
        </DesktopOnlyNotice>
      </template>
    </template>
  </main>
</template>

<style scoped>
.draft-view { display: flex; flex-direction: column; gap: var(--space-4); padding: var(--space-4); }
</style>

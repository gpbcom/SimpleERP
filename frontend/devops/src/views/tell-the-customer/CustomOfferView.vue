<script setup lang="ts">
import { ApiProblemError } from '@simpleerp/api-client'
import { storeToRefs } from 'pinia'
import { computed, inject, onMounted, ref, watch } from 'vue'
import { RouterLink, useRoute } from 'vue-router'

import type { OfferChoice } from '@/api/factoryOffer/factoryOfferTypes'
import ErrorMessage from '@/components/shared/ErrorMessage.vue'
import LoadProgress from '@/components/shared/LoadProgress.vue'
import OfflineBanner from '@/components/shared/OfflineBanner.vue'
import { useConnection } from '@/composables/connection/useConnection'
import { i18nKey } from '@/i18n/createDevopsI18n'
import { useLoadProgress } from '@/network/useLoadProgress'
import { useCurrentRolesStore } from '@/stores/currentRoles/currentRoles'
import { useFactoryOfferStore } from '@/stores/factoryOffer/factoryOffer'

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n

const route = useRoute()
const store = useFactoryOfferStore()
const { phase, offer, error } = storeToRefs(store)
const rolesStore = useCurrentRolesStore()
const { online } = useConnection()
const progress = useLoadProgress(1000)
const busy = ref(false)

const request = computed(() => Number(route.params.request))
const loading = computed(() => phase.value === 'idle' || phase.value === 'loading')
const problem = computed(() => (error.value instanceof ApiProblemError ? error.value : null))
const missing = computed(() => phase.value === 'error' && problem.value?.status === 404)
const failed = computed(() => phase.value === 'error' && !missing.value)
const refused = computed(() => phase.value === 'loaded' && error.value !== null)
const owner = computed(() => rolesStore.roles.includes('owner'))
const maintainer = computed(() => rolesStore.roles.includes('maintainer'))
const readOnly = computed(() => rolesStore.loaded && !owner.value && !maintainer.value)
const canChoose = computed(() => owner.value && offer.value !== null && offer.value.choice === null)
const disabled = computed(() => !online.value || busy.value)

async function reload(): Promise<void> {
  try {
    await store.load(request.value)
  } catch {
    // The store keeps the failure in `error`, which the template shows.
  }
}

async function choose(choice: OfferChoice): Promise<void> {
  busy.value = true
  try {
    await store.choose(choice)
  } catch {
    // The store keeps the refusal in `error`, which the template shows.
  } finally {
    busy.value = false
  }
}

async function makeOffer(): Promise<void> {
  busy.value = true
  try {
    await store.makeOffer(request.value)
  } catch {
    // The store keeps the refusal in `error`, which the template shows.
  } finally {
    busy.value = false
  }
}

watch(loading, (now) => {
  if (now) progress.start()
  else progress.stop()
})
watch(request, () => {
  void reload()
})
onMounted(() => {
  progress.start()
  void rolesStore.load()
  void reload()
})
</script>

<template>
  <section class="custom-offer">
    <header>
      <h1>{{ t('customOffer.title') }}</h1>
    </header>

    <OfflineBanner />

    <div
      v-if="loading"
      class="custom-offer__region"
      aria-busy="true"
    >
      <div
        v-if="progress.slow.value"
        role="status"
      >
        <span>{{ t('customOffer.loading') }}</span>
        <LoadProgress :label="t('customOffer.loading')" />
      </div>
      <div
        v-for="index in 3"
        :key="index"
        class="custom-offer__placeholder"
        data-placeholder-row
        aria-hidden="true"
      />
    </div>

    <template v-else>
      <p v-if="missing">
        {{ t('customOffer.none') }}
      </p>

      <ErrorMessage
        v-else-if="failed"
        :title="t('customOffer.error.title')"
        :why="problem ? undefined : t('customOffer.error.why')"
        :action-label="t('customOffer.error.retry')"
        :reference="problem?.code"
        :reference-label="t('customOffer.error.reference')"
        @action="reload"
      />

      <div
        v-else-if="offer"
        class="custom-offer__region"
      >
        <ErrorMessage
          v-if="refused"
          :title="t('customOffer.error.title')"
          :action-label="t('customOffer.error.retry')"
          :reference="problem?.code"
          :reference-label="t('customOffer.error.reference')"
          @action="reload"
        />
        <span class="custom-offer__badge">{{ t('customOffer.active') }}</span>
        <p>{{ offer.text }}</p>
        <p>{{ t('customOffer.aiDisclosed') }}</p>
        <p>{{ t('customOffer.noPrice') }}</p>
        <p v-if="readOnly">
          {{ t('customOffer.readOnly') }}
        </p>

        <div
          v-if="canChoose"
          class="custom-offer__actions"
        >
          <button
            type="button"
            :disabled="disabled"
            @click="choose('accepted')"
          >
            {{ t('customOffer.accept') }}
          </button>
          <button
            type="button"
            :disabled="disabled"
            @click="choose('declined')"
          >
            {{ t('customOffer.decline') }}
          </button>
        </div>
        <p v-else-if="offer.choice === 'accepted'">
          {{ t('customOffer.accepted') }}
        </p>
        <template v-else-if="offer.choice === 'declined'">
          <p>{{ t('customOffer.declined') }}</p>
          <RouterLink to="/public-requests">
            {{ t('customOffer.publicLink') }}
          </RouterLink>
        </template>
      </div>

      <div v-if="maintainer && (offer || missing)">
        <button
          type="button"
          :disabled="disabled"
          @click="makeOffer"
        >
          {{ t('customOffer.makeOffer') }}
        </button>
      </div>
    </template>
  </section>
</template>

<style scoped>
.custom-offer { display: flex; flex-direction: column; gap: var(--space-4); }
.custom-offer__region { display: flex; flex-direction: column; gap: var(--space-3); }
.custom-offer__actions { display: flex; gap: var(--space-3); }
.custom-offer__badge { align-self: flex-start; padding: var(--space-1) var(--space-3); border-radius: var(--radius-field); background: var(--color-surface-alt); font-weight: 600; }
.custom-offer__placeholder { height: var(--row-height); border-radius: var(--radius-field); background: var(--color-surface-alt); }
p { margin: 0; }
</style>

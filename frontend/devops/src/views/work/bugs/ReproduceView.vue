<script setup lang="ts">
import { computed, inject } from 'vue'
import { useRoute } from 'vue-router'

import { workClient } from '@/api/work/workClient'
import type { Reproduction } from '@/api/work/workTypes'
import { i18nKey } from '@/i18n/createDevopsI18n'
import MaskedText from '@/work/MaskedText.vue'
import StateBadge from '@/components/shared/StateBadge.vue'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

const route = useRoute()
const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(`work.reproduce.${key}`) : `work.reproduce.${key}`)
const id = computed(() => String(route.params.id))

function load(): Promise<Reproduction | null> {
  return workClient.getRecord('reproductions', id.value)
}
</script>

<template>
  <WorkScreenFrame
    screen-id="s-f25-08"
    title-key="work.reproduce.title"
    empty-key="work.reproduce.empty"
    read-only-key="work.reproduce.readOnly"
    :load="load"
  >
    <template #default="{ record }">
      <div class="reproduce">
        <header class="reproduce__head">
          <h2>{{ t('requestTitle') }}</h2>
          <StateBadge
            :state="record.state"
            :label="t('state.active')"
          />
        </header>
        <p class="reproduce__request">
          {{ record.request }}
        </p>
        <p
          v-if="record.healthDataExcluded"
          class="reproduce__note"
        >
          {{ t('healthExcluded') }}
        </p>
        <div
          v-if="record.reproduced === false"
          class="reproduce__none"
          role="status"
        >
          <strong>{{ t('cannotReproduce') }}</strong>
          <span>{{ t('cannotReproduceWhy') }}</span>
        </div>
        <section v-if="record.logs.length > 0">
          <h2>{{ t('logsTitle') }}</h2>
          <ul class="reproduce__list">
            <li
              v-for="(log, index) in record.logs"
              :key="index"
            >
              <MaskedText
                :text="log.text"
                :masked="log.masked"
              />
            </li>
          </ul>
        </section>
        <template v-if="record.reproduced !== false">
          <section v-if="record.steps.length > 0">
            <h2>{{ t('stepsTitle') }}</h2>
            <ol class="reproduce__list">
              <li
                v-for="(step, index) in record.steps"
                :key="index"
              >
                {{ step }}
              </li>
            </ol>
          </section>
          <section v-if="record.evidence.length > 0">
            <h2>{{ t('evidenceTitle') }}</h2>
            <ul class="reproduce__list">
              <li
                v-for="(item, index) in record.evidence"
                :key="index"
              >
                {{ item }}
              </li>
            </ul>
          </section>
        </template>
      </div>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.reproduce { display: flex; flex-direction: column; gap: var(--space-4); }
.reproduce h2 { margin: 0; font-size: 1rem; }
.reproduce__head { display: flex; align-items: center; gap: var(--space-3); }
.reproduce__request { margin: 0; }
.reproduce__note { margin: 0; color: var(--color-text-muted); }
.reproduce__none { display: flex; flex-direction: column; gap: var(--space-1); padding: var(--space-3) var(--space-4); border: 1px solid var(--color-error); border-radius: var(--radius-field); color: var(--color-error); }
.reproduce__list { margin: 0; padding-left: var(--space-5); display: flex; flex-direction: column; gap: var(--space-1); }
</style>

<script setup lang="ts">
import { computed, inject } from 'vue'
import { useRoute } from 'vue-router'

import { workClient } from '@/api/work/workClient'
import type { StudyNote } from '@/api/work/workTypes'
import { i18nKey } from '@/i18n/createDevopsI18n'
import StateBadge from '@/components/shared/StateBadge.vue'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(key) : key)
const route = useRoute()
const id = computed(() => (typeof route.params.id === 'string' ? route.params.id : ''))

function load(): Promise<StudyNote | null> {
  return workClient.getRecord('study-notes', id.value)
}
</script>

<template>
  <WorkScreenFrame
    screen-id="s-f25-05"
    title-key="work.study.title"
    empty-key="work.study.empty"
    read-only-key="work.study.readOnly"
    :load="load"
  >
    <template #default="{ record }">
      <div class="study">
        <header class="study__head">
          <StateBadge
            :state="record.state"
            :label="t('work.study.recorded')"
          />
        </header>
        <section class="study__block">
          <h2>{{ t('work.study.request') }}</h2>
          <p>{{ record.request }}</p>
        </section>
        <section
          class="study__block"
          :aria-label="t('work.study.specsRead')"
        >
          <h2>{{ t('work.study.specsRead') }}</h2>
          <ul>
            <li
              v-for="spec in record.specsRead"
              :key="spec"
            >
              {{ spec }}
            </li>
          </ul>
        </section>
        <section
          class="study__block"
          :aria-label="t('work.study.codeRead')"
        >
          <h2>{{ t('work.study.codeRead') }}</h2>
          <ul>
            <li
              v-for="file in record.codeRead"
              :key="file"
            >
              <code>{{ file }}</code>
            </li>
          </ul>
        </section>
        <section class="study__block">
          <h2>{{ t('work.study.summary') }}</h2>
          <p>{{ record.summary }}</p>
        </section>
        <section
          v-if="record.notices.length > 0"
          class="study__block"
          :aria-label="t('work.study.notices')"
        >
          <h2>{{ t('work.study.notices') }}</h2>
          <p
            v-for="notice in record.notices"
            :key="notice"
            class="study__notice"
          >
            {{ notice }}
          </p>
        </section>
      </div>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.study { display: flex; flex-direction: column; gap: var(--space-4); }
.study__block h2 { margin: 0 0 var(--space-2); font-size: 1rem; }
.study__block p, .study__block ul { margin: 0; }
.study__block ul { padding-left: var(--space-4); }
.study__block code { overflow-wrap: anywhere; }
.study__notice { padding: var(--space-3); border-radius: var(--radius-field); border: 1px solid var(--color-warning); }
</style>

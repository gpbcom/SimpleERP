<script setup lang="ts">
import { computed, inject } from 'vue'
import { useRoute } from 'vue-router'

import { workClient } from '@/api/work/workClient'
import type { RootCause } from '@/api/work/workTypes'
import { i18nKey } from '@/i18n/createDevopsI18n'
import WorkScreenFrame from '@/work/WorkScreenFrame.vue'

const i18n = inject(i18nKey)
if (!i18n) throw new Error('The i18n plugin is not installed.')
const { t } = i18n
const route = useRoute()
const id = computed(() => String(route.params.id ?? ''))

function load(): Promise<RootCause | null> {
  return workClient.getRootCause(id.value)
}
</script>

<template>
  <WorkScreenFrame
    screen-id="s-f25-09"
    title-key="work.rootCause.title"
    :load="load"
    empty-key="work.rootCause.empty"
    read-only-key="work.rootCause.readOnly"
  >
    <template #default="{ record }">
      <div class="root-cause">
        <section aria-labelledby="root-cause-trace">
          <h2 id="root-cause-trace">
            {{ t('work.rootCause.trace') }}
          </h2>
          <ol class="root-cause__trace">
            <li
              v-for="(step, index) in record.trace"
              :key="index"
            >
              {{ step }}
            </li>
          </ol>
        </section>
        <section aria-labelledby="root-cause-cause">
          <h2 id="root-cause-cause">
            {{ t('work.rootCause.cause') }}
          </h2>
          <p
            v-if="record.cause !== null"
            class="root-cause__cause"
          >
            {{ record.cause }}
          </p>
          <p
            v-else
            class="root-cause__unknown"
          >
            {{ t('work.rootCause.unknown') }}
          </p>
          <p v-if="record.location !== null">
            <span>{{ t('work.rootCause.location') }}: </span>
            <a
              :href="record.location.url"
              target="_blank"
              rel="noopener noreferrer"
            >{{ record.location.path }}:{{ record.location.line }}</a>
          </p>
        </section>
      </div>
    </template>
  </WorkScreenFrame>
</template>

<style scoped>
.root-cause { display: flex; flex-direction: column; gap: var(--space-4); }
h2 { margin: 0 0 var(--space-2); font-size: 1rem; }
p { margin: 0; }
.root-cause__trace { margin: 0; padding-left: 1.5rem; display: flex; flex-direction: column; gap: var(--space-2); }
.root-cause__unknown { color: var(--color-text-muted); }
a { overflow-wrap: anywhere; }
</style>

<script setup lang="ts">
import KpiStrip from '@/components/shared/KpiStrip.vue'

import { useRunResumeText } from './useRunResumeText'

defineProps<{
  repository: string
  repositories: string[]
  counts: Record<'active' | 'queued' | 'interrupted', number>
  busy?: boolean
}>()
defineEmits<{ (event: 'update:repository', value: string): void }>()
const t = useRunResumeText()
</script>

<template>
  <header class="runs-header">
    <h1>{{ t('title') }}</h1>
    <KpiStrip
      :label="t('kpi.label')"
      :busy="busy"
      :items="[
        { id: 'active', label: t('kpi.active'), value: counts.active },
        { id: 'queued', label: t('kpi.queued'), value: counts.queued },
        { id: 'interrupted', label: t('kpi.interrupted'), value: counts.interrupted },
      ]"
    />
    <label class="runs-header__picker">
      {{ t('fields.repository') }}
      <select
        :value="repository"
        @change="$emit('update:repository', ($event.target as HTMLSelectElement).value)"
      >
        <option
          v-for="name in repositories"
          :key="name"
          :value="name"
        >{{ name }}</option>
      </select>
    </label>
  </header>
</template>

<style scoped>
.runs-header { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-4); }
h1 { margin: 0; }
.runs-header__picker { display: flex; align-items: center; gap: var(--space-2); margin-left: auto; }
select { min-height: var(--field-height); padding: 0 var(--space-3); border: 1px solid var(--color-border); border-radius: var(--radius-field); background: var(--color-surface); color: inherit; font: inherit; }
</style>

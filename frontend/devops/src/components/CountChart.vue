<script setup lang="ts">
import { computed } from 'vue'

export interface CountChartItem {
  label: string
  count: number
}

const props = defineProps<{ label: string; items: CountChartItem[] }>()

const ROW = 28
const LABEL_W = 120
const BAR_W = 200

const max = computed(() => Math.max(1, ...props.items.map((item) => item.count)))
const height = computed(() => Math.max(1, props.items.length) * ROW)
const summary = computed(() => `${props.label}: ${props.items.map((item) => `${item.label} ${item.count}`).join(', ')}`)
</script>

<template>
  <svg
    class="count-chart"
    role="img"
    :aria-label="summary"
    :viewBox="`0 0 ${LABEL_W + BAR_W + 48} ${height}`"
  >
    <g
      v-for="(item, index) in items"
      :key="item.label"
      :transform="`translate(0 ${index * ROW})`"
    >
      <text
        x="0"
        y="18"
        class="count-chart__label"
      >{{ item.label }}</text>
      <rect
        :x="LABEL_W"
        y="6"
        :width="(item.count / max) * BAR_W"
        height="16"
        rx="4"
        class="count-chart__bar"
      />
      <text
        :x="LABEL_W + (item.count / max) * BAR_W + 6"
        y="18"
        class="count-chart__value"
      >{{ item.count }}</text>
    </g>
  </svg>
</template>

<style scoped>
.count-chart { width: 100%; max-width: 420px; }
.count-chart__label, .count-chart__value { fill: var(--color-text); font-size: 12px; }
.count-chart__bar { fill: var(--color-primary); }
</style>

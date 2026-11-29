<script setup lang="ts">
defineProps<{ title: string; message?: string }>()
</script>

<template>
  <div
    class="offline-banner"
    role="status"
  >
    <strong>{{ title }}</strong>
    <span v-if="message"> {{ message }}</span>
  </div>
</template>

<style scoped>
.offline-banner { padding: var(--space-3) var(--space-4); border: 1px solid var(--color-warning); border-radius: var(--radius-field); background: var(--color-surface-alt); color: var(--color-warning); }
</style>

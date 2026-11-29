<script setup lang="ts">
defineProps<{ title: string; message?: string }>()
</script>

<template>
  <div class="empty-state">
    <p class="empty-state__title">
      {{ title }}
    </p>
    <p
      v-if="message"
      class="empty-state__message"
    >
      {{ message }}
    </p>
    <div
      v-if="$slots.default"
      class="empty-state__actions"
    >
      <slot />
    </div>
  </div>
</template>

<style scoped>
.empty-state { display: flex; flex-direction: column; align-items: center; gap: var(--space-2); padding: var(--space-6) var(--space-4); text-align: center; }
.empty-state__title { margin: 0; font-size: 1.125rem; font-weight: 600; }
.empty-state__message { margin: 0; color: var(--color-text-muted); }
.empty-state__actions { margin-top: var(--space-2); }
</style>

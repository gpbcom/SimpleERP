<script setup lang="ts">
defineProps<{ title: string; why?: string; actionLabel?: string; reference?: string; referenceLabel?: string }>()
defineEmits<{ (event: 'action'): void }>()
</script>

<template>
  <div
    class="error-message"
    role="alert"
  >
    <p class="error-message__title">
      {{ title }}
    </p>
    <p
      v-if="why"
      class="error-message__why"
    >
      {{ why }}
    </p>
    <button
      v-if="actionLabel"
      type="button"
      @click="$emit('action')"
    >
      {{ actionLabel }}
    </button>
    <p
      v-if="reference"
      class="error-message__reference"
    >
      {{ referenceLabel }} <code>{{ reference }}</code>
    </p>
  </div>
</template>

<style scoped>
.error-message { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); padding: var(--space-4); border: 1px solid var(--color-error); border-radius: var(--radius-panel); }
p { margin: 0; }
.error-message__title { font-weight: 600; color: var(--color-error); }
.error-message__reference { font-size: 0.8125rem; color: var(--color-text-muted); }
</style>

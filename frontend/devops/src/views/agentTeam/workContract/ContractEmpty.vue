<script setup lang="ts">
import type { ContractContext } from './contractTypes'
import { useWorkContractText } from './useWorkContractText'

defineProps<{ context: ContractContext | null }>()
const t = useWorkContractText()
</script>

<template>
  <div class="contract-empty">
    <strong>{{ t('states.empty') }}</strong>
    <p>{{ t('states.emptyWhy') }}</p>
    <dl v-if="context">
      <dt>{{ t('states.progress') }}</dt>
      <dd>{{ context.progress }} %</dd>
      <dt>{{ t('states.cost') }}</dt>
      <dd>{{ context.cost_so_far.toFixed(2) }}</dd>
    </dl>
  </div>
</template>

<style scoped>
.contract-empty { padding: var(--space-6) 0; text-align: center; }
.contract-empty strong { font-size: 1.25rem; }
dl { display: flex; justify-content: center; gap: var(--space-3); margin: 0; }
dt { color: var(--color-text-muted); }
dd { margin: 0 var(--space-4) 0 0; font-weight: 600; }
</style>

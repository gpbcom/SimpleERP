<script setup lang="ts">
import type { VerificationRecord } from './candidateVerificationTypes'
import { useCandidateVerificationText } from './useCandidateVerificationText'

defineProps<{ item: VerificationRecord }>()
const t = useCandidateVerificationText()
</script>

<template>
  <div class="verification-verdict">
    <section v-if="item.signals.length > 0">
      <h2>{{ t('fields.signals') }}</h2>
      <ul>
        <li
          v-for="signal in item.signals"
          :key="signal"
        >
          {{ signal }}
        </li>
      </ul>
    </section>

    <section>
      <h2>{{ t('fields.reviewer') }}</h2>
      <p v-if="item.verdict">
        {{ t('fields.verdict') }}: {{ item.verdict }} {{ t('for') }} {{ item.candidate_commit.slice(0, 7) }}
      </p>
      <p v-else>
        {{ t('noVerdict') }}
      </p>
      <ul
        v-if="item.findings.length > 0"
        :aria-label="t('fields.findings')"
      >
        <li
          v-for="finding in item.findings"
          :key="`${finding.file}:${finding.line}`"
        >
          <code>{{ finding.file }}<template v-if="finding.line !== null">, {{ t('line') }} {{ finding.line }}</template></code>
          <span class="verification-verdict__consequence">{{ finding.consequence }}</span>
          <span class="verification-verdict__correction">{{ finding.correction }}</span>
        </li>
      </ul>
    </section>
  </div>
</template>

<style scoped>
.verification-verdict { display: flex; flex-direction: column; gap: var(--space-4); }
h2 { margin: 0; font-size: 1rem; }
ul { margin: 0; padding-left: var(--space-4); }
li > * + * { margin-left: var(--space-3); }
</style>

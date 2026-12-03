<script setup lang="ts">
import { createIntakeClient } from '@/api/intake/intakeClient'
import type { StateListQuery } from '@/api/intake/intakeTypes'

import AggregatedList, { type ListConfig, type ListRequest } from '../shared/AggregatedList.vue'

const client = createIntakeClient({ baseUrl: '', retries: 0, retryDelayMs: 0 })

const config: ListConfig = {
  id: 'user-features',
  rowKey: 'issue',
  linkKey: 'issue',
  columns: ['issue', 'state'],
  filters: ['state'],
  views: ['all', 'recently-changed'],
  openPath: '/user-ticket/',
  fetchPage: async (query: ListRequest) => {
    const page = await client.listUserFeatures(query as StateListQuery)
    return { ...page, items: page.items.map((item) => ({ ...item })) }
  },
}
</script>

<template>
  <AggregatedList :config="config" />
</template>

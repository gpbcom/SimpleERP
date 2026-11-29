<script setup lang="ts">
import { createIntakeClient } from '@/api/intakeClient'
import type { RequestListQuery } from '@/api/intakeTypes'

import AggregatedList, { type ListConfig, type ListRequest } from './AggregatedList.vue'

const client = createIntakeClient({ baseUrl: '', retries: 0, retryDelayMs: 0 })

const config: ListConfig = {
  id: 'requests',
  rowKey: 'reference',
  linkKey: 'company',
  columns: ['company', 'state', 'kind'],
  filters: ['state', 'company', 'kind'],
  views: ['all', 'recently-changed'],
  openPath: '/request-a-feature/',
  fetchPage: async (query: ListRequest) => {
    const page = await client.listRequests(query as RequestListQuery)
    return { ...page, items: page.items.map((item) => ({ ...item })) }
  },
}
</script>

<template>
  <AggregatedList :config="config" />
</template>

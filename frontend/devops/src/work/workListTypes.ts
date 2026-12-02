import type { WorkRecordBase } from '@/api/work/workTypes'

/** How a cell of the aggregated list is drawn. */
export type WorkListFormat = 'link' | 'badge' | 'text' | 'approval-label' | 'board-status'

/** One column of an aggregated work list: the record field, its label key and how its cell is drawn. */
export interface WorkListColumn {
  key: string
  labelKey: string
  format: WorkListFormat
}

/** One card of the KPI strip: the total of the list, or the count of one facet value when `facet` is given. */
export interface WorkListKpi {
  labelKey: string
  facet?: { field: string; value: string }
}

/** A row of an aggregated work list: any work record, read by the column keys. */
export type WorkListRow = WorkRecordBase & Record<string, unknown>

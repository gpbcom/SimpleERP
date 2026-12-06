/** The name of a quality figure. */
export type KpiName =
  | 'approval-rate'
  | 'time-to-triage'
  | 'time-to-ship'
  | 'repair-cycles'
  | 'first-pass-verification'
  | 'spec-check-pass-rate'
  | 'rework'

/** One quality figure, with the size of its sample. */
export interface KpiFigure {
  name: KpiName
  value: number | null
  unit: string
  sample_size: number
  enough: boolean
}

/** The figures of one work kind. */
export interface KindQuality {
  kind: string
  run_count: number
  figures: KpiFigure[]
  message: string | null
}

/** The quality report of a period. */
export interface QualityReport {
  period_from: string
  period_to: string
  overall: KpiFigure[]
  per_kind: KindQuality[]
  enough: boolean
  message: string | null
}

/** The cost of the runs of one work kind. */
export interface KindCost {
  work_kind: string
  runs: number
  cost_eur: string
}

/** The cost of one run. */
export interface RunCost {
  run_id: string
  request: number
  work_kind: string
  cost_eur: string
  turns: number
}

/** The costs of one request. */
export interface RequestCosts {
  request: number
  total_eur: string
  kinds: KindCost[]
  runs: RunCost[]
}

/** One page of request costs. */
export interface RequestCostsPage {
  items: RequestCosts[]
  page: number
  size: number
  total: number
}

/** Where a request stands against its budget. */
export type BudgetState = 'within' | 'warned' | 'reached'

/** The budget of a request and what it has spent (BR-F25-11). */
export interface BudgetStatus {
  request_id: number
  amount_eur: string | null
  spent_eur: string
  share_pct: string
  state: BudgetState
  thresholds_reached: number[]
}

/** A notice raised when a threshold of a budget is reached. */
export interface BudgetNotice {
  request_id: number
  kind: 'warning' | 'reached'
  threshold_pct: number
  spent_eur: string
  amount_eur: string
  raised_at: string
  recipients: string
}

/** One page of budget notices. */
export interface BudgetNoticePage {
  items: BudgetNotice[]
  page: number
  size: number
  total: number
}

/** Types of the intake API of the devops service (T1.08), as its models of `erp_devops.models` name them. */

export type RequestKind = 'bug' | 'feature'
export type RequestState = 'received' | 'studied' | 'planned' | 'shipped' | 'declined'

export interface MaskRegion {
  x_px: number
  y_px: number
  width_px: number
  height_px: number
}

/** A screenshot as the console holds it: the masked image and the rectangles painted over. */
export interface ScreenshotInput {
  image: Blob
  regions: MaskRegion[]
}

/** What the customer fills in; the client adds the kind. */
export interface IntakeInput {
  submissionId: string
  company: string
  reporter: string
  text: string
  examples?: string[]
  security?: boolean
  companySectors?: string[]
  screenshot?: ScreenshotInput
}

/** The body of `POST /v1/intake/requests`. */
export interface IntakeSubmission {
  submission_id: string
  request: { company: string; reporter: string; kind: RequestKind; text: string }
  examples: string[]
  security: boolean
  company_sectors: string[]
  screenshot: { png_base64: string; regions: MaskRegion[] } | null
}

export interface IntakeReceipt {
  reference: string
  status: RequestState
  private?: boolean
  issue?: number | null
}

export interface RequestItem {
  reference: string
  company: string
  reporter: string
  kind: RequestKind
  text?: string | null
  status: RequestState
  private: boolean
  issue?: number | null
}

export interface UserFeatureItem {
  issue: number
  label: string
  ticket: number
  state: string
}

export interface UserTicketItem {
  issue: number
  component_label: string
  reporters: number
  state: string
}

export interface TriageSummary {
  severity: string
  priority: number
  state: string
}

export interface UserTicketDetail extends UserTicketItem {
  feature: UserFeatureItem
  triage: TriageSummary
}

export interface TicketDraft {
  reference: string
  component_label: string
  labels: string[]
  reporter: string
}

/** One page of a list, paged on the server (D408). */
export interface ListPage<T> {
  items: T[]
  next_cursor: string | null
  total: number
  facets: Record<string, Record<string, number>>
}

export interface ListQuery {
  cursor?: string
  limit?: number
  view?: string
}

export interface RequestListQuery extends ListQuery {
  company?: string
  kind?: RequestKind
  status?: RequestState
}

export interface StateListQuery extends ListQuery {
  state?: string
}

export interface IntakeClientOptions {
  baseUrl: string
  fetch?: typeof fetch
  retries?: number
  retryDelayMs: number
}

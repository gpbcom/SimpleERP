/** Why a call to the intake API failed, in the three ways the console tells the customer about (BR-F25-09). */
export type IntakeErrorKind = 'offline' | 'unavailable' | 'refused'

/** An RFC 9457 problem body, as the problem handler of the devops service answers it. */
export interface IntakeProblem {
  type?: string
  title?: string
  status?: number
  detail?: string
  code?: string
  [member: string]: unknown
}

/** The one error the intake client throws. */
export class IntakeError extends Error {
  readonly kind: IntakeErrorKind
  readonly problem: IntakeProblem | null
  readonly status: number | null

  constructor(kind: IntakeErrorKind, problem: IntakeProblem | null = null, status: number | null = null) {
    super(problem?.detail ?? problem?.title ?? kind)
    this.name = 'IntakeError'
    this.kind = kind
    this.problem = problem
    this.status = status
  }
}

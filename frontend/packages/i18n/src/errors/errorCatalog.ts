import type { Catalogs } from '../types'

import en from '../catalogues/en/errors.json' with { type: 'json' }
import fr from '../catalogues/fr/errors.json' with { type: 'json' }

export interface ErrorCatalogEntry {
  readonly titleKey: string
  readonly whyKey: string
  readonly actionKey: string
  readonly reference?: string
}

export const ERROR_COMMON_KEYS = ['errors.common.cancel', 'errors.common.reference'] as const

export const errorCatalog: Readonly<Record<string, ErrorCatalogEntry>> = {
  'UNEXPECTED-ERROR-01': {
    titleKey: 'errors.unexpected-error-01.title',
    whyKey: 'errors.unexpected-error-01.why',
    actionKey: 'errors.unexpected-error-01.action',
    reference: 'UNEXPECTED-ERROR-01',
  },
  'SERVICE-FAILURE-01': {
    titleKey: 'errors.service-failure-01.title',
    whyKey: 'errors.service-failure-01.why',
    actionKey: 'errors.service-failure-01.action',
    reference: 'SERVICE-FAILURE-01',
  },
  'OPERATION-NOT-SUPPORTED-01': {
    titleKey: 'errors.operation-not-supported-01.title',
    whyKey: 'errors.operation-not-supported-01.why',
    actionKey: 'errors.operation-not-supported-01.action',
    reference: 'OPERATION-NOT-SUPPORTED-01',
  },
  'INVALID-INPUT-01': {
    titleKey: 'errors.invalid-input-01.title',
    whyKey: 'errors.invalid-input-01.why',
    actionKey: 'errors.invalid-input-01.action',
    reference: 'INVALID-INPUT-01',
  },
  'SITE-CLOSE-01': {
    titleKey: 'errors.site-close-01.title',
    whyKey: 'errors.site-close-01.why',
    actionKey: 'errors.site-close-01.action',
    reference: 'SITE-CLOSE-01',
  },
  'CONTEXT-COMPANY-01': {
    titleKey: 'errors.context.no-company.title',
    whyKey: 'errors.context.no-company.why',
    actionKey: 'errors.context.no-company.action',
    reference: 'CONTEXT-COMPANY-01',
  },
  'CONTEXT-USER-01': {
    titleKey: 'errors.context.no-user.title',
    whyKey: 'errors.context.no-user.why',
    actionKey: 'errors.context.no-user.action',
    reference: 'CONTEXT-USER-01',
  },
  'RIGHTS-DENIED-01': {
    titleKey: 'errors.rights.no-policy.title',
    whyKey: 'errors.rights.no-policy.why',
    actionKey: 'errors.rights.no-policy.action',
    reference: 'RIGHTS-DENIED-01',
  },
  'RIGHTS-DENIED-02': {
    titleKey: 'errors.rights.policy-denied.title',
    whyKey: 'errors.rights.policy-denied.why',
    actionKey: 'errors.rights.policy-denied.action',
    reference: 'RIGHTS-DENIED-02',
  },
  'RIGHTS-COMPANY-01': {
    titleKey: 'errors.rights.other-company.title',
    whyKey: 'errors.rights.other-company.why',
    actionKey: 'errors.rights.other-company.action',
    reference: 'RIGHTS-COMPANY-01',
  },
  'PLATFORM-ROUTE-01': {
    titleKey: 'errors.platform-route-01.title',
    whyKey: 'errors.platform-route-01.why',
    actionKey: 'errors.platform-route-01.action',
    reference: 'PLATFORM-ROUTE-01',
  },
  'PLATFORM-METHOD-01': {
    titleKey: 'errors.platform-method-01.title',
    whyKey: 'errors.platform-method-01.why',
    actionKey: 'errors.platform-method-01.action',
    reference: 'PLATFORM-METHOD-01',
  },
  'PLATFORM-REQUEST-01': {
    titleKey: 'errors.platform-request-01.title',
    whyKey: 'errors.platform-request-01.why',
    actionKey: 'errors.platform-request-01.action',
    reference: 'PLATFORM-REQUEST-01',
  },
  'PLATFORM-INTERNAL-01': {
    titleKey: 'errors.platform-internal-01.title',
    whyKey: 'errors.platform-internal-01.why',
    actionKey: 'errors.platform-internal-01.action',
    reference: 'PLATFORM-INTERNAL-01',
  },
}

const FALLBACK_ENTRY: ErrorCatalogEntry = {
  titleKey: 'errors.fallback.title',
  whyKey: 'errors.fallback.why',
  actionKey: 'errors.fallback.action',
}

export function resolveErrorCode(code: string | null | undefined): ErrorCatalogEntry {
  if (!code || !Object.prototype.hasOwnProperty.call(errorCatalog, code)) {
    return FALLBACK_ENTRY
  }
  return errorCatalog[code] as ErrorCatalogEntry
}

/** The texts of the error catalogue and of its shared labels, by language code. */
export const errorCatalogs: Catalogs = { en, fr }

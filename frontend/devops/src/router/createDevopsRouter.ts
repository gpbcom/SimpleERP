import { createRouter, createWebHistory, type Router } from 'vue-router'

import { requireRole } from '@/router/requireRole'
import { routes } from '@/router/routes'

export function createDevopsRouter(): Router {
  const router = createRouter({ history: createWebHistory(), routes })
  router.beforeEach(requireRole)
  return router
}

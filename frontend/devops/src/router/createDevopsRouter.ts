import { createRouter, createWebHistory, type Router } from 'vue-router'

import { routes } from '@/router/routes'

export function createDevopsRouter(): Router {
  return createRouter({ history: createWebHistory(), routes })
}

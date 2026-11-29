import type { RouteRecordRaw } from 'vue-router'

import { intakeRoutes } from '@/views/intake/intakeRoutes'
import { userTicketRoutes } from '@/views/intake/userTicketRoutes'
import { listRoutes } from '@/views/lists/listRoutes'

export const routes: RouteRecordRaw[] = [
  { path: '/', redirect: '/requests' },
  ...listRoutes,
  ...intakeRoutes,
  ...userTicketRoutes,
]

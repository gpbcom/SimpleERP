import { createPinia } from 'pinia'
import { createApp, type App as VueApp } from 'vue'

import App from '@/App.vue'
import { createDevopsI18n } from '@/i18n/createDevopsI18n'
import { createDevopsRouter } from '@/router/createDevopsRouter'

export function createDevopsApp(): VueApp {
  const app = createApp(App)
  app.use(createPinia())
  app.use(createDevopsRouter())
  app.use(createDevopsI18n())
  return app
}

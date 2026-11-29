import { defineConfig } from '@playwright/test'

const VIEWPORT = { width: 1440, height: 900 }

export default defineConfig({
  testDir: '.',
  testMatch: '**/*.e2e.ts',
  outputDir: '../test-results',
  forbidOnly: Boolean(process.env.CI),
  reporter: [['list'], ['html', { outputFolder: '../playwright-report', open: 'never' }]],
  use: {
    baseURL: process.env.ERP_E2E_BASE_URL ?? 'http://localhost:8081',
    trace: 'retain-on-failure',
    video: 'retain-on-failure',
    screenshot: 'only-on-failure',
  },
  projects: [
    { name: 'light', use: { browserName: 'chromium', viewport: VIEWPORT, colorScheme: 'light', locale: 'en-GB' } },
    { name: 'dark', use: { browserName: 'chromium', viewport: VIEWPORT, colorScheme: 'dark', locale: 'en-GB' } },
  ],
})

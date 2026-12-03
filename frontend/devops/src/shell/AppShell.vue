<script setup lang="ts">
import { computed, inject, onMounted } from 'vue'
import { RouterLink, RouterView, useRoute } from 'vue-router'

import { i18nKey } from '@/i18n/createDevopsI18n'
import { navigationItems } from '@/navigation/items'
import { useCurrentRolesStore } from '@/stores/currentRoles/currentRoles'

const i18n = inject(i18nKey)
const t = (key: string): string => (i18n ? i18n.t(key) : key)

const route = useRoute()
const rolesStore = useCurrentRolesStore()
const visibleItems = computed(() =>
  navigationItems.filter((item) => !item.roles || item.roles.some((role) => rolesStore.roles.includes(role))),
)
onMounted(() => {
  void rolesStore.load()
})

function applyTheme(dark: boolean): void {
  document.documentElement.setAttribute('data-theme', dark ? 'dark' : 'light')
}

const query = window.matchMedia('(prefers-color-scheme: dark)')
applyTheme(query.matches)
query.addEventListener('change', (event) => applyTheme(event.matches))
</script>

<template>
  <a
    class="skip-link"
    href="#main"
  >{{ t('shell.skipToContent') }}</a>
  <div class="shell">
    <header
      class="top-bar"
      :aria-label="t('shell.topBar')"
    >
      <strong>{{ t('shell.brand') }}</strong>
    </header>
    <nav
      class="side-nav"
      :aria-label="t('shell.navigation')"
    >
      <ul>
        <li
          v-for="item in visibleItems"
          :key="item.id"
        >
          <RouterLink :to="item.to">{{ t(item.labelKey) }}</RouterLink>
        </li>
      </ul>
    </nav>
    <main
      id="main"
      class="content"
      tabindex="-1"
    >
      <div
        v-if="route.query.notAllowed"
        role="alert"
      >
        <strong>{{ t('agentTeam.shared.notAllowed.title') }}</strong>
        <p>{{ t('agentTeam.shared.notAllowed.why') }}</p>
      </div>
      <RouterView />
    </main>
  </div>
</template>

<style scoped>
.skip-link {
  position: absolute;
  left: var(--space-2);
  top: -3rem;
  padding: var(--space-2) var(--space-3);
  background: var(--color-primary);
  color: var(--color-surface);
  border-radius: var(--radius-field);
  z-index: 10;
}
.skip-link:focus {
  top: var(--space-2);
}
.shell {
  display: grid;
  grid-template-columns: 16rem minmax(0, 1fr);
  grid-template-rows: 3.5rem 1fr;
  min-height: 100vh;
}
.top-bar {
  grid-column: 1 / -1;
  display: flex;
  align-items: center;
  padding: 0 var(--space-4);
  background: var(--color-surface);
  border-bottom: 1px solid var(--color-border);
}
.side-nav {
  padding: var(--space-3);
  background: var(--color-surface-alt);
  border-right: 1px solid var(--color-border);
}
.side-nav ul {
  list-style: none;
  margin: 0;
  padding: 0;
}
.side-nav a {
  display: block;
  padding: var(--space-2) var(--space-3);
  border-radius: var(--radius-field);
  color: var(--color-text);
  text-decoration: none;
}
.side-nav a.router-link-active {
  background: var(--color-surface);
  color: var(--color-primary);
}
.content {
  min-width: 0;
  padding: var(--space-4);
}
@media (max-width: 720px) {
  .shell {
    grid-template-columns: minmax(0, 1fr);
    grid-template-rows: 3.5rem auto 1fr;
  }
  .side-nav {
    border-right: 0;
    border-bottom: 1px solid var(--color-border);
  }
}
</style>

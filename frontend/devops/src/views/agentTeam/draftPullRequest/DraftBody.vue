<script setup lang="ts">
import CommitId from '../shared/CommitId.vue'
import type { DraftPullRequest } from './draftPullRequestTypes'
import { useDraftText } from './useDraftText'

defineProps<{ draft: DraftPullRequest }>()
const t = useDraftText()
</script>

<template>
  <div class="draft-body">
    <section>
      <h2>{{ t('sections.issueAndProblem') }}</h2>
      <p>{{ draft.issue_and_problem }}</p>
    </section>
    <section>
      <h2>{{ t('sections.changes') }}</h2>
      <p>{{ draft.changes }}</p>
    </section>
    <section>
      <h2>{{ t('sections.acceptance') }}</h2>
      <p>
        {{ t('acceptance', { passed: draft.acceptance.passed, total: draft.acceptance.total }) }}
        <CommitId :commit="draft.verified_commit" />
      </p>
    </section>
    <section>
      <h2>{{ t('sections.commands') }}</h2>
      <table>
        <thead>
          <tr>
            <th scope="col">
              {{ t('columns.command') }}
            </th>
            <th scope="col">
              {{ t('columns.exitCode') }}
            </th>
          </tr>
        </thead>
        <tbody>
          <tr
            v-for="command in draft.commands"
            :key="command.name"
          >
            <td>{{ command.name }}</td>
            <td>{{ command.exit_code }}</td>
          </tr>
        </tbody>
      </table>
      <a :href="draft.evidence_url">{{ t('actions.evidence') }}</a>
    </section>
    <section v-if="draft.ticket.kind === 'FRONTEND' && draft.specification_screenshots.length > 0">
      <h2>{{ t('sections.specification') }}</h2>
      <div class="draft-body__shots">
        <img
          v-for="shot in draft.specification_screenshots"
          :key="shot.url"
          :src="shot.url"
          :alt="shot.label"
        >
      </div>
    </section>
    <section>
      <h2>{{ t('sections.knownLimits') }}</h2>
      <p>{{ draft.known_limits }}</p>
    </section>
    <section>
      <h2>{{ t('sections.howToReview') }}</h2>
      <p>{{ draft.how_to_review }}</p>
    </section>
    <section aria-labelledby="draft-github-ci">
      <h2 id="draft-github-ci">
        {{ t('sections.githubCi') }}
      </h2>
      <p>{{ draft.github_ci.summary }}</p>
    </section>
  </div>
</template>

<style scoped>
.draft-body { display: flex; flex-direction: column; gap: var(--space-4); }
.draft-body h2 { margin: 0 0 var(--space-2); font-size: 1rem; }
.draft-body p { margin: 0; }
.draft-body table { border-collapse: collapse; }
.draft-body th, .draft-body td { text-align: left; padding: var(--space-1) var(--space-3); border-bottom: 1px solid var(--color-border); }
.draft-body__shots { display: flex; flex-wrap: wrap; gap: var(--space-3); }
.draft-body__shots img { max-width: 20rem; border: 1px solid var(--color-border); border-radius: var(--radius-field); }
</style>

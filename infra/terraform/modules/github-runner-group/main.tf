data "github_repository" "this" {
  name = var.repository
}

resource "github_actions_runner_group" "this" {
  name                       = var.name
  visibility                 = "selected"
  selected_repository_ids    = [data.github_repository.this.repo_id]
  restricted_to_workflows    = true
  selected_workflows         = [for workflow in var.workflows : "${data.github_repository.this.full_name}/${workflow}@${var.ref}"]
  allows_public_repositories = false
}

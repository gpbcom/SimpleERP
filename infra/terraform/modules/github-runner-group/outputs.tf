output "runner_group" {
  description = "The runner group: its name, its repository, its visibility, its workflow restriction and the workflows it selects."
  value = {
    name                       = github_actions_runner_group.this.name
    repository                 = data.github_repository.this.full_name
    visibility                 = github_actions_runner_group.this.visibility
    restricted_to_workflows    = github_actions_runner_group.this.restricted_to_workflows
    allows_public_repositories = github_actions_runner_group.this.allows_public_repositories
    selected_workflows         = github_actions_runner_group.this.selected_workflows
  }
}

mock_provider "github" {
  mock_data "github_repository" {
    defaults = {
      repo_id   = 123
      full_name = "gpbcom/SimpleERP"
    }
  }
}

variables {
  name       = "simpleerp-devops-agents"
  repository = "SimpleERP"
  workflows  = [".github/workflows/agent.yml"]
}

run "only_this_repository_may_use_the_group" {
  command = plan

  assert {
    condition     = github_actions_runner_group.this.visibility == "selected"
    error_message = "The runner group must be visible to selected repositories only."
  }

  assert {
    condition     = length(github_actions_runner_group.this.selected_repository_ids) == 1
    error_message = "The runner group must select exactly one repository."
  }

  assert {
    condition     = contains(github_actions_runner_group.this.selected_repository_ids, 123)
    error_message = "The runner group must select the repository id 123."
  }
}

run "the_group_is_restricted_to_workflows_and_closed_to_public_repositories" {
  command = plan

  assert {
    condition     = github_actions_runner_group.this.restricted_to_workflows == true
    error_message = "The runner group must be restricted to selected workflows."
  }

  assert {
    condition     = github_actions_runner_group.this.allows_public_repositories == false
    error_message = "The runner group must not allow public repositories."
  }
}

run "the_workflows_are_taken_from_the_develop_branch_by_default" {
  command = plan

  assert {
    condition     = length(github_actions_runner_group.this.selected_workflows) == 1
    error_message = "The runner group must select exactly one workflow."
  }

  assert {
    condition     = contains(github_actions_runner_group.this.selected_workflows, "gpbcom/SimpleERP/.github/workflows/agent.yml@refs/heads/develop")
    error_message = "The selected workflow must be gpbcom/SimpleERP/.github/workflows/agent.yml@refs/heads/develop."
  }
}

run "the_output_carries_the_same_values" {
  command = plan

  assert {
    condition     = output.runner_group.name == "simpleerp-devops-agents"
    error_message = "The runner group output must carry the name simpleerp-devops-agents."
  }

  assert {
    condition     = output.runner_group.repository == "gpbcom/SimpleERP"
    error_message = "The runner group output must carry the repository gpbcom/SimpleERP."
  }

  assert {
    condition     = output.runner_group.visibility == "selected"
    error_message = "The runner group output must carry the visibility selected."
  }

  assert {
    condition     = output.runner_group.restricted_to_workflows == true
    error_message = "The runner group output must say it is restricted to workflows."
  }

  assert {
    condition     = output.runner_group.allows_public_repositories == false
    error_message = "The runner group output must say it refuses public repositories."
  }

  assert {
    condition     = contains(output.runner_group.selected_workflows, "gpbcom/SimpleERP/.github/workflows/agent.yml@refs/heads/develop")
    error_message = "The runner group output must carry the selected workflow with its branch."
  }
}

run "an_empty_workflow_list_is_refused" {
  command = plan

  variables {
    workflows = []
  }

  expect_failures = [var.workflows]
}

run "a_workflow_outside_the_workflows_folder_is_refused" {
  command = plan

  variables {
    workflows = ["scripts/agent.yml"]
  }

  expect_failures = [var.workflows]
}

run "the_ref_of_a_pull_request_is_refused" {
  command = plan

  variables {
    ref = "refs/pull/1/merge"
  }

  expect_failures = [var.ref]
}

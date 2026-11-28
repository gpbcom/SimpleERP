mock_provider "scaleway" {}

mock_provider "github" {
  mock_data "github_repository" {
    defaults = {
      repo_id   = 123
      full_name = "gpbcom/SimpleERP"
    }
  }
}

variables {
  name              = "simple-erp"
  region            = "fr-par"
  network_cidr      = "10.1.0.0/16"
  runner_group_name = "simpleerp-devops-agents"
  repository        = "SimpleERP"
  agent_workflows   = [".github/workflows/agent.yml"]
}

run "wiring" {
  command = plan

  assert {
    condition     = output.cloud.name == "scaleway"
    error_message = "The root must call the scaleway cloud module."
  }

  assert {
    condition     = output.network.cloud == output.cloud.name && output.network.region == var.region
    error_message = "The network must belong to the root's cloud and region."
  }

  assert {
    condition     = output.cluster.cloud == output.cloud.name && output.cluster.region == var.region
    error_message = "The cluster must belong to the root's cloud and region."
  }

  assert {
    condition     = output.cluster.name == "simple-erp-runners"
    error_message = "The cluster must be named simple-erp-runners."
  }

  assert {
    condition     = output.cluster.network == output.network.name
    error_message = "The cluster must sit on the network."
  }

  assert {
    condition     = output.network.cidr == var.network_cidr
    error_message = "The network must use the given CIDR."
  }

  assert {
    condition     = output.runner_group.name == var.runner_group_name
    error_message = "The runner group must carry the given name."
  }

  assert {
    condition = (
      output.runner_group.visibility == "selected"
      && output.runner_group.restricted_to_workflows == true
      && output.runner_group.allows_public_repositories == false
    )
    error_message = "The runner group must be selected, restricted to workflows and closed to public repositories."
  }

  assert {
    condition     = contains(output.runner_group.selected_workflows, "gpbcom/SimpleERP/.github/workflows/agent.yml@refs/heads/develop") && length(output.runner_group.selected_workflows) == 1
    error_message = "The runner group must allow only the agent workflow on develop."
  }
}

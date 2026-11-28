module "cloud" {
  source = "../../modules/clouds/ovhcloud"

  region = var.region
}

module "runners_cluster" {
  source = "../../modules/runners-cluster"

  cloud        = module.cloud.cloud
  name         = var.name
  network_cidr = var.network_cidr
}

module "runner_group" {
  source = "../../modules/github-runner-group"

  name       = var.runner_group_name
  repository = var.repository
  workflows  = var.agent_workflows
}

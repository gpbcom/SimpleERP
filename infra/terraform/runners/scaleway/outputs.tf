output "cloud" {
  description = "The cloud the runners' cluster runs on."
  value       = module.cloud.cloud
}

output "network" {
  description = "The runners' private network."
  value       = module.runners_cluster.network
}

output "cluster" {
  description = "The runners' Kubernetes cluster."
  value       = module.runners_cluster.cluster
}

output "runner_group" {
  description = "The GitHub runner group the runners register in."
  value       = module.runner_group.runner_group
}

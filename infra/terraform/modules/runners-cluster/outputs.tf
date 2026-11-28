output "network" {
  description = "The network of the runners: its cloud, region, name and address range."
  value       = module.network.network
}

output "cluster" {
  description = "The runners' managed Kubernetes cluster: its cloud, region, name and the name of its network."
  value       = module.kubernetes_cluster.cluster
}

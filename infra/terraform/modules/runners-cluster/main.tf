module "network" {
  source = "../network"

  cloud = var.cloud
  name  = "${var.name}-runners"
  cidr  = var.network_cidr
}

module "kubernetes_cluster" {
  source = "../kubernetes-cluster"

  cloud   = var.cloud
  name    = "${var.name}-runners"
  network = module.network.network
}

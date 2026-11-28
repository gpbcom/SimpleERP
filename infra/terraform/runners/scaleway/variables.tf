variable "name" {
  type        = string
  description = "The name that prefixes every resource of the runners' cluster."
}

variable "region" {
  type        = string
  description = "The region of the cloud where the runners' cluster runs."
}

variable "network_cidr" {
  type        = string
  description = "The address range of the runners' private network, in CIDR notation."
}

variable "runner_group_name" {
  type        = string
  description = "The name of the GitHub runner group the runners register in."
}

variable "repository" {
  type        = string
  description = "The name of the one repository allowed to use the runner group."
}

variable "agent_workflows" {
  type        = list(string)
  description = "The workflow files of the repository allowed to run on the runner group."
}

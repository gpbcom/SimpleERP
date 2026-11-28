variable "name" {
  description = "Name of the runner group the runners register in: lower case letters, digits and hyphens."
  type        = string

  validation {
    condition     = can(regex("^[a-z0-9-]+$", var.name))
    error_message = "The name must hold lower case letters, digits and hyphens only."
  }
}

variable "repository" {
  description = "Name of the one repository allowed to use the runner group."
  type        = string

  validation {
    condition     = trimspace(var.repository) != ""
    error_message = "The repository must not be blank."
  }
}

variable "workflows" {
  description = "Workflow files of the repository allowed to run on the group, such as .github/workflows/agent.yml."
  type        = list(string)

  validation {
    condition     = length(var.workflows) >= 1
    error_message = "At least one workflow must be given."
  }

  validation {
    condition     = alltrue([for workflow in var.workflows : can(regex("^\\.github/workflows/[A-Za-z0-9._-]+\\.ya?ml$", workflow))])
    error_message = "Each workflow must be a file of .github/workflows ending in .yml or .yaml."
  }
}

variable "ref" {
  description = "Branch the selected workflows are taken from, so that a pull request ref never reaches the runners."
  type        = string
  default     = "refs/heads/develop"

  validation {
    condition     = can(regex("^refs/heads/[A-Za-z0-9._/-]+$", var.ref))
    error_message = "The ref must be a branch ref such as refs/heads/develop."
  }
}

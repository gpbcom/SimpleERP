variable "cloud" {
  type = object({
    name   = string
    region = string
  })
  description = "The cloud the runners' cluster belongs to: its name (ovhcloud or scaleway) and its European region."

  validation {
    condition     = contains(["ovhcloud", "scaleway"], var.cloud.name)
    error_message = "Invalid cloud name. Must be ovhcloud or scaleway."
  }

  validation {
    condition     = trimspace(var.cloud.region) != ""
    error_message = "Invalid cloud region. Must not be blank."
  }

  validation {
    condition = (
      var.cloud.name == "ovhcloud" ? (
        can(regex("^(GRA|SBG|RBX|DE|WAW)[0-9]+$", var.cloud.region)) || contains(["EU-WEST-PAR", "EU-SOUTH-MIL"], var.cloud.region)
        ) : var.cloud.name == "scaleway" ? (
        contains(["fr-par", "nl-ams", "pl-waw"], var.cloud.region)
      ) : true
    )
    error_message = "Invalid cloud region. Must be a European region of the cloud: GRA, SBG, RBX, DE or WAW followed by digits, EU-WEST-PAR or EU-SOUTH-MIL for ovhcloud, and fr-par, nl-ams or pl-waw for scaleway."
  }
}

variable "name" {
  type        = string
  description = "The name of the platform, in lower case letters, digits and hyphens, starting with a letter. The runners' resources add the suffix -runners to it."

  validation {
    condition     = can(regex("^[a-z]([a-z0-9-]{0,53}[a-z0-9])?$", var.name))
    error_message = "Invalid name. Must start with a lower case letter, use only lower case letters, digits and hyphens, end with a letter or a digit, and hold at most 55 characters."
  }
}

variable "network_cidr" {
  type        = string
  description = "The address range of the runners' network, in CIDR notation."

  validation {
    condition     = can(cidrnetmask(var.network_cidr))
    error_message = "Invalid network_cidr. Must be an IPv4 range in CIDR notation, such as 10.1.0.0/16."
  }
}

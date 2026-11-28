variables {
  cloud        = { name = "ovhcloud", region = "GRA11" }
  name         = "simple-erp"
  network_cidr = "10.1.0.0/16"
}

run "the_cluster_and_the_network_are_named_after_the_runners" {
  command = plan

  assert {
    condition     = output.cluster.name == "simple-erp-runners"
    error_message = "The cluster must be named simple-erp-runners."
  }

  assert {
    condition     = output.network.name == "simple-erp-runners"
    error_message = "The network must be named simple-erp-runners."
  }
}

run "the_cluster_sits_on_the_network" {
  command = plan

  assert {
    condition     = output.cluster.network == output.network.name
    error_message = "The cluster must sit on the network of the runners."
  }
}

run "the_network_uses_the_cidr_given" {
  command = plan

  assert {
    condition     = output.network.cidr == "10.1.0.0/16"
    error_message = "The network must use the network_cidr given."
  }
}

run "both_carry_the_cloud_and_the_region_given" {
  command = plan

  assert {
    condition     = output.cluster.cloud == "ovhcloud" && output.network.cloud == "ovhcloud"
    error_message = "The cluster and the network must carry the cloud ovhcloud."
  }

  assert {
    condition     = output.cluster.region == "GRA11" && output.network.region == "GRA11"
    error_message = "The cluster and the network must carry the region GRA11."
  }
}

run "scaleway_fr_par_is_accepted" {
  command = plan

  variables {
    cloud = { name = "scaleway", region = "fr-par" }
  }

  assert {
    condition     = output.cluster.cloud == "scaleway" && output.cluster.region == "fr-par"
    error_message = "The cluster must carry the cloud scaleway and the region fr-par."
  }
}

run "ovhcloud_bhs5_is_refused" {
  command = plan

  variables {
    cloud = { name = "ovhcloud", region = "BHS5" }
  }

  expect_failures = [var.cloud]
}

run "ovhcloud_uk1_is_refused" {
  command = plan

  variables {
    cloud = { name = "ovhcloud", region = "UK1" }
  }

  expect_failures = [var.cloud]
}

run "ovhcloud_us_east_va_1_is_refused" {
  command = plan

  variables {
    cloud = { name = "ovhcloud", region = "US-EAST-VA-1" }
  }

  expect_failures = [var.cloud]
}

run "scaleway_us_east_1_is_refused" {
  command = plan

  variables {
    cloud = { name = "scaleway", region = "us-east-1" }
  }

  expect_failures = [var.cloud]
}

run "an_unknown_cloud_is_refused" {
  command = plan

  variables {
    cloud = { name = "aws", region = "eu-west-1" }
  }

  expect_failures = [var.cloud]
}

run "a_name_with_capitals_is_refused" {
  command = plan

  variables {
    name = "Simple-ERP"
  }

  expect_failures = [var.name]
}

run "a_name_of_56_characters_is_refused" {
  command = plan

  variables {
    name = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
  }

  expect_failures = [var.name]
}

terraform {
  backend "s3" {
    bucket       = "cdebite-tfstate-alani-eu-central-1"
    key          = "infrastructure/terraform.tfstate"
    region       = "eu-central-1"
    encrypt      = true
    use_lockfile = true
  }
}
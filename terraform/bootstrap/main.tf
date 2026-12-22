terraform {
  required_version = ">= 1.10.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = "eu-central-1"
}

resource "aws_s3_bucket" "terraform_state_alani" {
  bucket        = "cdebite-tfstate-alani-eu-central-1"
  force_destroy = false

  lifecycle {
    prevent_destroy = true
  }

  tags = {
    Project     = "CDEBite"
    Environment = "dev"
    Owner       = "alani"
    Purpose     = "Terraform remote state"
  }
}

resource "aws_s3_bucket_versioning" "state_versioning_alani" {
  bucket = aws_s3_bucket.terraform_state_alani.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "state_encryption_alani" {
  bucket = aws_s3_bucket.terraform_state_alani.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

resource "aws_s3_bucket_public_access_block" "state_public_access_alani" {
  bucket = aws_s3_bucket.terraform_state_alani.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
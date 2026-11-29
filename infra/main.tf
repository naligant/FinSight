provider "aws" {
  region = var.aws_region
}

data "aws_caller_identity" "current" {}

module "lake" {
  source      = "./modules/s3"
  project     = var.project
  environment = var.environment
  account_id  = data.aws_caller_identity.current.account_id
}

module "iam" {
  source      = "./modules/iam"
  project     = var.project
  environment = var.environment
  bucket_arn  = module.lake.bucket_arn
}

module "budget" {
  source             = "./modules/budget"
  project            = var.project
  environment        = var.environment
  monthly_budget_usd = var.monthly_budget_usd
  alert_email        = var.alert_email
}

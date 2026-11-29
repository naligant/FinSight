variable "project" {
  description = "Resource name prefix."
  type        = string
  default     = "finsight"
}

variable "environment" {
  description = "dev or prod. Use a separate Terraform workspace or state file for each."
  type        = string
}

variable "aws_region" {
  description = "AWS region for the lake and budget."
  type        = string
  default     = "us-east-1"
}

variable "monthly_budget_usd" {
  description = "Monthly cost budget. The alert fires at 80% actual and 100% forecast."
  type        = string
}

variable "alert_email" {
  description = "Inbox that confirms the AWS Budgets subscription. Replace the placeholder before apply."
  type        = string
}

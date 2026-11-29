output "lake_bucket" {
  description = "Raw and Iceberg lake bucket."
  value       = module.lake.bucket_name
}

output "pipeline_role_arn" {
  description = "Role for ECS tasks and Lambda functions that read and write the lake."
  value       = module.iam.role_arn
}

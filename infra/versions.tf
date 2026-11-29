terraform {
  required_version = ">= 1.6"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }

  # Local state is enough for a first apply. Move to an S3 backend before
  # more than one person runs terraform against the same environment.
}

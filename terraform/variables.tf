
variable "aws_region" {
  description = "AWS region where InfraPilot infrastructure will be deployed"
  type        = string
  default     = "ap-south-1"
}

variable "project_name" {
  description = "Name of our DevOps project"
  type        = string
  default     = "infrapilot"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"
}

variable "instance_type" {
  description = "EC2 instance type for our servers"
  type        = string
  default     = "t3.micro"
}

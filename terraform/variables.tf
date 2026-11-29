
# AWS Region
variable "aws_region" {
  description = "AWS region for InfraPilot infrastructure"
  type        = string
  default     = "ap-south-1"
}

# Project Configuration
variable "project_name" {
  description = "Name of the InfraPilot project"
  type        = string
  default     = "infrapilot"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"
}

# Web Server Configuration
variable "instance_type" {
  description = "EC2 instance type for Web Server"
  type        = string
  default     = "t3.micro"
}

# Monitoring Server Configuration
variable "monitoring_instance_type" {
  description = "EC2 instance type for Monitoring Server"
  type        = string
  default     = "t3.small"
}

# SSH and Dashboard Access
variable "allowed_ssh_cidr" {
  description = "Public IP allowed to access SSH and Flask dashboard"
  type        = list(string)
  default     = ["152.59.119.98/32"]
}

# AWS EC2 Key Pair
variable "key_pair_name" {
  description = "AWS EC2 key pair name for SSH access"
  type        = string
  default     = "infrapilot-key"
}




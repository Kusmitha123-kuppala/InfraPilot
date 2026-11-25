# InfraPilot

**Automated Infrastructure Provisioning, Configuration Management and Monitoring Using Terraform, Puppet and Nagios**

## Project Overview

InfraPilot is a DevOps automation platform designed to provision cloud infrastructure, configure application servers and monitor infrastructure health.

The project integrates Terraform for infrastructure provisioning, Puppet for configuration management, Nagios Core for infrastructure monitoring and Flask for a centralized monitoring dashboard.

## Architecture

1. Terraform provisions AWS EC2 instances.
2. Puppet configures the Web Server and installs Apache.
3. Apache hosts the application website and health endpoint.
4. Nagios Core monitors the Web Server and HTTP service.
5. Flask provides a centralized dashboard to display infrastructure and monitoring information.

## Technology Stack

- AWS EC2
- Terraform
- Puppet
- Nagios Core
- Apache HTTP Server
- Python and Flask
- HTML, CSS, JavaScript
- Bootstrap 5
- Git and GitHub

## Project Structure

- `terraform/` – Infrastructure provisioning
- `puppet/` – Configuration management
- `nagios/` – Monitoring configuration
- `dashboard/` – Flask application and frontend
- `scripts/` – Automation scripts
- `docs/` – Project documentation
- `tests/` – Test cases

## Project Status

Currently in the local setup and infrastructure configuration stage. AWS deployment and monitoring functionality will be implemented and verified in subsequent stages.

## Security

AWS credentials, SSH private keys and Terraform state files must not be committed to the public repository.

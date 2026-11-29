# InfraPilot – Automated Infrastructure Provisioning, Configuration Management & Monitoring

**An end-to-end DevOps automation project using Terraform, AWS EC2, Puppet, Nagios Core and Python Flask.**

## Project Overview

InfraPilot is a DevOps automation platform designed to provision cloud infrastructure, automate server configuration and monitor infrastructure health through centralized monitoring.

The project demonstrates Infrastructure as Code (IaC), Configuration Management, Infrastructure Monitoring and a Flask-based monitoring dashboard.

## Live Deployment

- **Monitoring Dashboard:** http://65.1.134.137/dashboard/
- **Nagios Monitoring:** http://65.1.134.137/nagios/

*Note: These links use EC2 public IP addresses, which may change if the instances are stopped and restarted.*

## Architecture

1. **Infrastructure Provisioning:** Terraform provisions AWS EC2 instances and configures networking and security groups.
2. **Configuration Management:** Puppet installs and configures Apache HTTP Server on the Web Server.
3. **Web Hosting:** Apache serves the configured website.
4. **Infrastructure Monitoring:** Nagios Core monitors Web Server availability and Apache HTTP service health.
5. **Remote Monitoring:** NRPE enables Nagios to execute custom checks on the Web Server, including Puppet configuration verification.
6. **Monitoring Dashboard:** Python Flask and psutil display system metrics and Nagios monitoring status through a web interface.
7. **Reverse Proxy:** Apache exposes the Flask dashboard through the `/dashboard/` route.

## Technology Stack

| Category | Technologies |
|---|---|
| Cloud | AWS EC2 |
| Infrastructure as Code | Terraform |
| Configuration Management | Puppet |
| Monitoring | Nagios Core, NRPE |
| Web Server | Apache HTTP Server |
| Backend | Python, Flask |
| System Metrics | psutil |
| Frontend | HTML, CSS, JavaScript |
| Version Control | Git, GitHub |
| Operating System | Ubuntu Linux |

## Project Structure

```text
InfraPilot/
├── dashboard/
│   └── app.py
├── docs/
├── nagios/
│   └── infrapilot.cfg
├── puppet/
│   └── webserver.pp
├── scripts/
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── versions.tf
├── tests/
├── Dockerfile
├── requirements.txt
├── .gitignore
└── README.md
```

## Key Features
- Automated AWS EC2 infrastructure provisioning using Terraform.
- Automated Apache installation and configuration using Puppet.
- Infrastructure and service monitoring using Nagios Core.
- Remote monitoring through NRPE.
- Custom Nagios plugin for Puppet configuration verification.
- Flask monitoring dashboard with CPU, memory and disk utilization.
- Real-time display of host and service monitoring states.
- Apache reverse proxy integration for dashboard access.

## Monitoring and Validation

The deployment was validated through:
- Successful Terraform configuration validation and infrastructure provisioning.
- Successful Puppet manifest execution and idempotency verification.
- Apache service availability checks.
- Nagios host and service monitoring.
- Successful remote NRPE checks.
- Custom Puppet configuration monitoring.
- Flask dashboard deployment using Gunicorn and systemd.

## Security Considerations
- AWS credentials and SSH private keys are excluded from version control.
- Terraform state and variable files are excluded using `.gitignore`.
- NRPE access is restricted to the Monitoring Server.
- The Flask application runs behind Apache reverse proxy and Gunicorn.

## Project Status
**Deployed and operational.** Infrastructure provisioning, configuration management, monitoring and dashboard integration have been implemented and validated on AWS EC2.

## Author
**Kusmitha Kuppala**

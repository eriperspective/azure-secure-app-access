# Azure Secure Application Access

This project demonstrates secure application access to Azure Storage and Key Vault using Terraform and Python. It focuses on identity-based access, private endpoints, and secure secret retrieval.

## Objectives

- Deploy an application environment using either Azure Functions or a virtual machine.
- Configure a managed identity for the application.
- Grant least-privilege access to Storage and Key Vault.
- Use Key Vault references or SDK calls for secret retrieval.
- Enable diagnostic logging for auditing and monitoring.
- Validate access programmatically using a Python script.

## Architecture Overview

The deployment includes:

- Application environment with managed identity
- Storage Account with private endpoint
- Key Vault with RBAC and firewall rules
- Log Analytics workspace for diagnostics
- Python script demonstrating identity-based access

A diagram is included in the diagrams directory.

## Repository Structure

app/
diagrams/
docs/
terraform/
README.md

## Prerequisites

- Azure CLI
- Terraform
- Python 3.9 or later

## Deployment

1. Authenticate with Azure CLI.
2. Navigate to the terraform directory.
3. Run `terraform init`.
4. Run `terraform plan` to review changes.
5. Run `terraform apply` to deploy the environment.

## Validation

1. Navigate to the app directory.
2. Install dependencies using `pip install -r requirements.txt`.
3. Run the script to validate identity-based access.

## Security Controls Implemented

- Managed identity for application authentication
- Private endpoints for Storage and Key Vault
- RBAC for least-privilege access
- Key Vault secret retrieval without stored credentials
- Diagnostic logging and monitoring

## Documentation

Additional details are available in the docs directory, including security controls, threat model, and design decisions.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
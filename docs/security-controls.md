# Security Controls

## Identity and Access Management
- Managed identity for application authentication
- RBAC for Storage and Key Vault
- No secrets stored in code or configuration

## Network Security
- Private endpoints for Storage and Key Vault
- Virtual network integration for Function App
- Private DNS zone for internal resolution

## Data Protection
- Encryption at rest enabled by default
- Secure secret storage in Key Vault

## Monitoring and Logging
- Diagnostic settings for Storage, Key Vault, and Function App
- Log Analytics workspace for centralized logging

## Governance
- Resource naming standards
- Separation of configuration into logical Terraform files

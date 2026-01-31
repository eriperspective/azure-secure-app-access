# Threat Model

## Threat: Unauthorized Access to Secrets
Mitigation:
- Secrets stored in Key Vault
- RBAC for least-privilege access
- Managed identity authentication

## Threat: Public Exposure of Services
Mitigation:
- Private endpoints for Storage and Key Vault
- Private DNS zones for internal resolution
- No public access enabled

## Threat: Misconfiguration
Mitigation:
- Terraform ensures consistent deployment
- Diagnostic settings provide visibility
- Clear separation of responsibilities across Terraform files

## Threat: Lateral Movement
Mitigation:
- Network segmentation through virtual networks
- Private endpoints restrict access paths
- Logging supports detection of suspicious activity

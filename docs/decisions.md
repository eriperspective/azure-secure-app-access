# Design Decisions

## Use of Managed Identity
Managed identity was selected to eliminate the need for stored credentials. This aligns with identity-first security principles and reduces the risk of secret exposure.

## Use of Private Endpoints
Private endpoints ensure that Storage and Key Vault are accessible only through the virtual network. This prevents public exposure and supports zero trust design.

## Use of Function App
A Function App was selected as the application environment because it supports managed identity and integrates well with Key Vault and Storage.

## Use of Diagnostic Settings
Diagnostic settings are enabled to route logs to a Log Analytics workspace. This supports monitoring, auditing, and incident investigation.

## Use of Terraform
Terraform ensures reproducible, version-controlled infrastructure. The configuration is modular and separated into logical files for clarity.

# Test Identity-Based Access

This document explains how to run the identity validation script included in this project. The script verifies that the application environment can access Azure Key Vault and Azure Storage using a system-assigned managed identity.

## Prerequisites

Before running the script, ensure the following conditions are met:

1. The Function App or virtual machine has a system-assigned managed identity enabled.
2. RBAC role assignments have been applied through Terraform:
   - Key Vault Secrets User for Key Vault access
   - Storage Blob Data Reader for Storage access
3. The resources have been deployed using Terraform.

## Update Script Placeholders

Open the file `test_identity_access.py` and replace the following placeholders with the actual resource names created during deployment:

<replace-with-key-vault-name>
<replace-with-storage-account-name>


These values can be found in the Terraform outputs or in the Azure portal.

## Install Dependencies

Navigate to the `app` directory and install the required Python packages:

pip install -r requirements.txt


## Run the Script

Execute the script to validate access:

python test_identity_access.py


## Expected Output

If the managed identity is configured correctly, you will see:

- Confirmation that the script successfully retrieved a secret from Key Vault.
- A list of containers retrieved from the Storage Account.

If access fails, the script will print an error message indicating the reason.

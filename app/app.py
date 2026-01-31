from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
from azure.storage.blob import BlobServiceClient

def main():
    credential = DefaultAzureCredential()

    key_vault_url = "https://<replace-with-key-vault-name>.vault.azure.net"
    storage_account_name = "<replace-with-storage-account-name>"
    container_name = "<replace-with-container-name>"

    try:
        secret_client = SecretClient(vault_url=key_vault_url, credential=credential)
        secret = secret_client.get_secret("sample-secret")
        print("Retrieved secret value:", secret.value)
    except Exception as e:
        print("Failed to retrieve secret.")
        print(str(e))

    try:
        blob_url = f"https://{storage_account_name}.blob.core.windows.net"
        blob_client = BlobServiceClient(account_url=blob_url, credential=credential)
        containers = blob_client.list_containers()
        print("Storage access successful. Containers:")
        for c in containers:
            print(c["name"])
    except Exception as e:
        print("Failed to access storage.")
        print(str(e))

if __name__ == "__main__":
    main()

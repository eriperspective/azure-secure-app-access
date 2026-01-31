from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
from azure.storage.blob import BlobServiceClient

def test_key_vault_access(key_vault_name):
    credential = DefaultAzureCredential()
    vault_url = f"https://{key_vault_name}.vault.azure.net"

    try:
        client = SecretClient(vault_url=vault_url, credential=credential)
        secret = client.get_secret("sample-secret")
        print("Key Vault access successful.")
        print("Retrieved secret value:", secret.value)
    except Exception as e:
        print("Key Vault access failed.")
        print(str(e))


def test_storage_access(storage_account_name):
    credential = DefaultAzureCredential()
    account_url = f"https://{storage_account_name}.blob.core.windows.net"

    try:
        client = BlobServiceClient(account_url=account_url, credential=credential)
        containers = client.list_containers()
        print("Storage access successful. Containers:")
        for c in containers:
            print(c["name"])
    except Exception as e:
        print("Storage access failed.")
        print(str(e))


def main():
    key_vault_name = "<replace-with-key-vault-name>"
    storage_account_name = "<replace-with-storage-account-name>"

    print("Testing Key Vault access")
    test_key_vault_access(key_vault_name)

    print("\nTesting Storage access")
    test_storage_access(storage_account_name)


if __name__ == "__main__":
    main()

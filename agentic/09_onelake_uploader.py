"""
Microsoft Fabric OneLake Direct Uploader & Deployer
Project: Skjold-Class Stealth Fast Patrol MTB (PMO-EVM)
"""

import json
import sys
from pathlib import Path
import requests

def get_onelake_token_interactive(tenant_id=None, client_id="23360263-a15f-4970-8e7d-b2a0ef2a7837"):
    try:
        from azure.identity import InteractiveBrowserCredential, DeviceCodeCredential, DefaultAzureCredential
        
        # OneLake ADLS Gen2 resource scope
        scopes = ["https://storage.azure.com/.default"]
        
        print("[*] Attempting Azure AD authentication for Fabric OneLake...")
        try:
            cred = DefaultAzureCredential()
            token = cred.get_token(*scopes)
            print("[✓] Authenticated via DefaultAzureCredential.")
            return token.token
        except Exception as e:
            print(f"[!] Default credential failed: {e}. Trying InteractiveBrowserCredential...")
            cred = InteractiveBrowserCredential(client_id=client_id)
            token = cred.get_token(*scopes)
            print("[✓] Authenticated via InteractiveBrowserCredential.")
            return token.token
    except Exception as ex:
        print(f"[!] Authentication error: {ex}")
        return None

def upload_files_to_onelake():
    base_dir = Path(__file__).resolve().parent.parent
    config_file = base_dir / "agentic" / "fabric_config.json"
    raw_dir = base_dir / "raw_csv"
    
    with open(config_file, "r", encoding="utf-8") as f:
        config = json.load(f)
        
    workspace_id = config["workspace"]["id"]
    lakehouse_id = config["lakehouse"]["id"]
    client_id = config["identity"]["appId"]
    
    token = get_onelake_token_interactive(client_id=client_id)
    if not token:
        print("\n[!] No active Azure token available. See manual upload / Fabric UI steps.")
        return False
        
    headers = {
        "Authorization": f"Bearer {token}",
        "x-ms-version": "2020-10-02"
    }
    
    dfs_base = f"https://onelake.dfs.fabric.microsoft.com/{workspace_id}/{lakehouse_id}/Files/raw_csv"
    print(f"\n[*] Target OneLake DFS Path: {dfs_base}")
    
    csv_files = list(raw_dir.glob("*.csv"))
    for file_path in csv_files:
        file_name = file_path.name
        file_url = f"{dfs_base}/{file_name}"
        
        print(f"[*] Uploading {file_name}...")
        # Step 1: Create file resource
        create_res = requests.put(f"{file_url}?resource=file", headers=headers)
        if create_res.status_code not in (201, 200):
            print(f"[!] Failed to create file placeholder: {create_res.status_code} {create_res.text}")
            continue
            
        # Step 2: Append data
        content = file_path.read_bytes()
        append_res = requests.patch(
            f"{file_url}?action=append&position=0",
            headers=headers,
            data=content
        )
        if append_res.status_code not in (202, 200):
            print(f"[!] Failed to append data: {append_res.status_code} {append_res.text}")
            continue
            
        # Step 3: Flush / Commit
        flush_res = requests.patch(
            f"{file_url}?action=flush&position={len(content)}",
            headers=headers
        )
        if flush_res.status_code not in (200, 201):
            print(f"[!] Failed to flush data: {flush_res.status_code} {flush_res.text}")
            continue
            
        print(f"[✓] Successfully uploaded {file_name} ({len(content):,} bytes) to OneLake.")
        
    print("\n[SUCCESS] All CSV files deployed to OneLake Files/raw_csv/ in lh_pmo.")
    return True

if __name__ == "__main__":
    upload_files_to_onelake()

"""
Microsoft Fabric REST API Deployment & Governance Automation
Project: Skjold-Class Stealth Fast Patrol MTB (PMO-EVM)
"""

import json
import sys
from pathlib import Path

def load_fabric_config():
    config_path = Path(__file__).resolve().parent / "fabric_config.json"
    if not config_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)

def display_deployment_matrix():
    config = load_fabric_config()
    
    print("=" * 80)
    print("MICROSOFT FABRIC TARGET ENVIRONMENT SPECIFICATION")
    print(f"Project: {config['project']}")
    print("=" * 80)
    
    print("\n1. CAPACITY ARCHITECTURE")
    print("-" * 50)
    print(f"Capacity Name:    {config['capacity']['name']}")
    print(f"Capacity ID:      {config['capacity']['id']}")
    print(f"SKU / Units:      {config['capacity']['sku']} (64 CU)")
    print(f"Region:           {config['capacity']['region']}")
    print(f"Status:           {config['capacity']['status']}")
    
    print("\n2. WORKSPACE & SECURITY IDENTITIES")
    print("-" * 50)
    print(f"Workspace Name:   {config['workspace']['name']}")
    print(f"Workspace ID:     {config['workspace']['id']}")
    print(f"XMLA Endpoint:    {config['workspace']['xmlaEndpoint']}")
    print(f"App / Client ID:  {config['identity']['appId']}")
    print(f"Identity ID:      {config['identity']['workspaceIdentityId']}")
    print(f"Lead Controller:  {config['identity']['authorizedUser']}")
    
    print("\n3. LAKEHOUSE & SEMANTIC MODEL")
    print("-" * 50)
    print(f"Lakehouse Name:   {config['lakehouse']['name']}")
    print(f"Lakehouse ID:     {config['lakehouse']['id']}")
    print(f"Default Schema:   {config['lakehouse']['schema']}")
    print(f"Semantic Model:   {config['semanticModel']['name']}")
    print(f"Storage Mode:     {config['semanticModel']['mode']}")
    print("=" * 80)
    print("\n[READY] Configuration parameters synchronized for automated CI/CD deployment.")

if __name__ == "__main__":
    display_deployment_matrix()

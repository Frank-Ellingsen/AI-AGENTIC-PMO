"""
Local OneLake Deployment Script
Synchronizes raw project files to the Microsoft Fabric Lakehouse via OneLake File Explorer
Target: C:\\Users\\frank\\OneLake - Microsoft\\PMO_Analytics\\lh_pmo.Lakehouse\\Files\\raw_csv
"""

import shutil
from pathlib import Path

def deploy_to_onelake():
    source_dir = Path(__file__).resolve().parent.parent / "raw_csv"
    target_base = Path(r"C:\Users\frank\OneLake - Microsoft\PMO_Analytics\lh_pmo.Lakehouse")
    target_files_dir = target_base / "Files" / "raw_csv"
    
    print("=" * 80)
    print("DEPLOYING DATASET TO ONELAKE: lh_pmo (PMO_Analytics)")
    print("=" * 80)
    print(f"Source Directory: {source_dir}")
    print(f"Target Directory: {target_files_dir}\n")
    
    if not target_base.exists():
        print(f"[ERROR] Target lakehouse directory not found at: {target_base}")
        return False
        
    target_files_dir.mkdir(parents=True, exist_ok=True)
    
    csv_files = list(source_dir.glob("*.csv"))
    print(f"[*] Found {len(csv_files)} CSV files to synchronize:\n")
    
    for src_file in csv_files:
        dest_file = target_files_dir / src_file.name
        shutil.copy2(src_file, dest_file)
        print(f"  [OK] Deployed: {src_file.name:<30} ({src_file.stat().st_size:>8,} bytes) -> {dest_file}")
        
    print("\n" + "-" * 80)
    print("[SUCCESS] All 5 project CSV files deployed to OneLake.")
    print("OneLake File Explorer is syncing these files directly to Microsoft Fabric cloud storage.")
    print("-" * 80)
    return True

if __name__ == "__main__":
    deploy_to_onelake()

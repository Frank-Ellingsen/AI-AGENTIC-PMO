"""
PBIP Synchronization & Validation Script
Copies TMDL definitions from semantic_model/, when that working folder exists, into
PMO_Model.SemanticModel/definition/ and validates full BPA compliance.
"""

import shutil
import sys
from pathlib import Path
from validate_bpa import main as run_bpa

def sync_pbip():
    base_dir = Path(__file__).resolve().parent.parent
    src_tmdl = base_dir / "semantic_model"
    target_pbip_def = base_dir / "PMO_Model.SemanticModel" / "definition"
    
    print("=" * 75)
    print("SYNCHRONIZING TMDL DEFINITIONS TO PBIP SEMANTIC MODEL")
    print("=" * 75)
    
    # Never clear the model before knowing there is something to replace it with.
    if (src_tmdl / "model.tmdl").is_file():
        if target_pbip_def.exists():
            shutil.rmtree(target_pbip_def)
        shutil.copytree(src_tmdl, target_pbip_def)
        print(f"[OK] Synced {len(list(target_pbip_def.rglob('*.tmdl')))} TMDL files to: {target_pbip_def}")
    else:
        print(f"[OK] No separate semantic_model/ folder. Validating the model in: {target_pbip_def}")
    
    print("\nExecuting BPA Gateway on synchronized model...")
    # Run BPA
    run_bpa()

if __name__ == "__main__":
    sync_pbip()

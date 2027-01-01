"""
Master Audit & Pipeline Orchestrator
Project: Skjold-Class Stealth Fast Patrol MTB (AI Agentic PMO)
Author: Frank Ellingsen (Lead Project Controller)

Executes complete end-to-end audit, validation, semantic model synchronization,
PBIR report generation, and stakeholder export reporting suite.
"""

import sys
import subprocess
import time
from pathlib import Path

def run_step(step_num: int, title: str, script_name: str, base_dir: Path) -> bool:
    print("\n" + "=" * 90)
    print(f"STEP {step_num}: {title.upper()}")
    print(f"Executing: python agentic/{script_name}")
    print("=" * 90)
    
    script_path = base_dir / "agentic" / script_name
    if not script_path.exists():
        print(f"[ERROR] Script not found: {script_path}")
        return False
        
    start_time = time.time()
    res = subprocess.run([sys.executable, str(script_path)], capture_output=True, text=True)
    duration = time.time() - start_time
    
    if res.stdout:
        print(res.stdout.strip())
    if res.stderr and res.returncode != 0:
        print("[STDERR]", res.stderr.strip())
        
    if res.returncode == 0:
        print(f"\n[PASSED] Step {step_num} completed successfully in {duration:.2f}s")
        return True
    else:
        print(f"\n[FAILED] Step {step_num} failed with return code {res.returncode}")
        return False

def main() -> bool:
    base_dir = Path(__file__).resolve().parent.parent
    
    print("=" * 90)
    print("AI AGENTIC PMO — MASTER AUDIT & PIPELINE ORCHESTRATION")
    print("Skjold-Class Corvette / Stealth Fast Patrol MTB Lifetime Extension & Upgrade Program")
    print(f"Lead Project Controller: Frank Ellingsen | Base Directory: {base_dir}")
    print("=" * 90)
    
    pipeline_steps = [
        (1, "Data Profiling & Referential Integrity Audit", "08_data_profile_audit.py"),
        (2, "DuckDB Analytical EVM & S-Curve Validator", "05_duckdb_evm_validator.py"),
        (3, "Best Practice Analyzer (BPA) Gateway Linting", "validate_bpa.py"),
        (4, "TMDL Semantic Model Synchronization to PBIP", "11_sync_pbip.py"),
        (5, "Enhanced PBIR 15-Page Visual Suite Generator", "14_generate_stakeholder_reports.py"),
        (6, "Stakeholder & Project Charter Report Exporter", "15_export_stakeholder_charter_reports.py"),
        (7, "Executive Project Brief Generator", "16_generate_project_brief_report.py")
    ]
    
    results = []
    overall_start = time.time()
    
    for num, title, script in pipeline_steps:
        success = run_step(num, title, script, base_dir)
        results.append((num, title, script, success))
        if not success:
            print(f"\n[FATAL] Pipeline halted at Step {num}: {title}")
            break
            
    total_time = time.time() - overall_start
    
    print("\n" + "=" * 90)
    print("MASTER PIPELINE EXECUTION SUMMARY")
    print("=" * 90)
    all_passed = True
    for num, title, script, success in results:
        status_badge = "[PASSED]" if success else "[FAILED]"
        if not success:
            all_passed = False
        print(f"Step {num:02d}: {title:<52} [{script:<32}] {status_badge}")
        
    print("-" * 90)
    complete = all_passed and len(results) == len(pipeline_steps)
    if complete:
        print(f">>> ALL {len(pipeline_steps)} PIPELINE STAGES PASSED (100% SUCCESS) in {total_time:.2f}s.")
        print(">>> Platform is fully verified, synchronized, and production-ready for Microsoft Fabric.")
    else:
        print(">>> ONE OR MORE STEPS FAILED. Please review the error logs above.")
    print("=" * 90)
    return complete

if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(0 if main() else 1)

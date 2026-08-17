#!/usr/bin/env python
"""
AI Agentic PMO & Project Controlling Interactive Control Center
Author: Frank Ellingsen (Lead Project Controller)

Provides an interactive CLI guide and project orchestration wizard for:
- Executing master end-to-end data pipelines and BPA validation
- Creating/scaffolding brand new engineering, defense, and maritime PMO projects
- Launching Power BI Enhanced Reports (PBIP)
- Generating publication-ready stakeholder and executive project briefs
- Reviewing IFRS 15, IAS 37, and cost capitalization standards
"""

import os
import sys
import json
import subprocess
import time
from pathlib import Path

# Ensure UTF-8 stdout on Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = Path(__file__).resolve().parent

def print_header():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 92)
    print("   ⚓  AI AGENTIC PMO & PROJECT CONTROLLING CONTROL CENTER")
    print("   Lead Project Controller: Frank Ellingsen | Standards: EVM ANSI-748 + IFRS + Fabric")
    print(f"   Active Workspace: {BASE_DIR}")
    print("=" * 92)

def print_menu():
    print("\n[MAIN NAVIGATION MENU]")
    print(" -----------------------------------------------------------------------------------------")
    print(" [1] 🚀 Run Master End-to-End Pipeline Audit (Data Profile + BPA + TMDL + PBIR + Reports)")
    print(" [2] 📊 Launch Microsoft Power BI Project (PMO_Model.pbip)")
    print(" [3] 🏗️  Create / Scaffold a Brand New Project (Interactive Project Wizard)")
    print(" [4] 📈 Generate Executive Project Brief & Stakeholder Reports")
    print(" [5] 🛡️  Run Best Practice Analyzer (BPA Gateway) & TMDL Direct Lake Sync")
    print(" [6] 🔍 Inspect Data Quality, Table Volumes & Foreign Key Integrity")
    print(" [7] 📑 View IFRS & Project Controls Governance Standards (IFRS 15, IAS 37/16/38)")
    print(" [8] 📁 List All Registered Projects in Multi-Project Hub")
    print(" [9] 📌 View Power BI Service Dashboard Pinning & Alerting Guide")
    print(" [10] 🌐 Open Interactive Web Portal (index.html)")
    print(" [0] 🚪 Exit Control Center")
    print(" -----------------------------------------------------------------------------------------")

def run_script(script_path: str, title: str):
    print(f"\n>>> Executing: {title}...")
    full_path = BASE_DIR / script_path
    if not full_path.exists():
        print(f"[ERROR] Script not found: {full_path}")
        return
    start = time.time()
    res = subprocess.run([sys.executable, str(full_path)], text=True)
    duration = time.time() - start
    print(f"\n[INFO] Finished in {duration:.2f}s (Exit code: {res.returncode})")

def launch_pbip():
    pbip_file = BASE_DIR / "PMO_Model.pbip"
    print(f"\n>>> Opening {pbip_file.name} in Microsoft Power BI Desktop...")
    if os.name == "nt":
        os.startfile(str(pbip_file))
    else:
        subprocess.run(["xdg-open", str(pbip_file)])
    print("[OK] Launch command dispatched to Windows Shell.")

def interactive_new_project():
    print("\n" + "=" * 80)
    print("🏗️  NEW PROJECT SCAFFOLDING WIZARD")
    print("=" * 80)
    
    project_id = input("Enter Project ID [e.g. PRJ-2026-NORDIC]: ").strip()
    if not project_id:
        project_id = f"PRJ-{int(time.time())}"
        
    project_name = input("Enter Project Name [e.g. Arctic Patrol Vessel Modernization]: ").strip()
    if not project_name:
        project_name = "New Engineering Project"
        
    currency = input("Enter Currency [default NOK]: ").strip().upper()
    if not currency:
        currency = "NOK"
        
    lead_controller = input("Enter Lead Project Controller [default Frank Ellingsen]: ").strip()
    if not lead_controller:
        lead_controller = "Frank Ellingsen"
        
    project_manager = input("Enter Project Manager [default Delivery Lead]: ").strip()
    if not project_manager:
        project_manager = "Delivery Lead"
        
    sponsor = input("Enter Executive Sponsor [default Naval Materiel Command]: ").strip()
    if not sponsor:
        sponsor = "Naval Materiel Command"
        
    bac_str = input("Enter Baseline Budget at Completion (BAC) [default 100000000]: ").strip()
    try:
        baseline_bac = float(bac_str.replace(",", "").replace(" ", ""))
    except Exception:
        baseline_bac = 100000000.0
        
    start_date = input("Enter Start Date [YYYY-MM-DD, default 2026-01-31]: ").strip()
    if not start_date:
        start_date = "2026-01-31"
        
    finish_date = input("Enter Finish Date [YYYY-MM-DD, default 2026-12-31]: ").strip()
    if not finish_date:
        finish_date = "2026-12-31"
        
    status_date = input("Enter Initial Accounting Status Date [YYYY-MM-DD, default 2026-06-30]: ").strip()
    if not status_date:
        status_date = "2026-06-30"

    print("\n>>> Scaffolding project directory and templates...")
    try:
        from agentic.scaffold_new_project import scaffold_project
        proj_dir = scaffold_project(
            project_id=project_id,
            project_name=project_name,
            currency=currency,
            lead_controller=lead_controller,
            project_manager=project_manager,
            project_sponsor=sponsor,
            start_date=start_date,
            finish_date=finish_date,
            status_date=status_date,
            baseline_bac=baseline_bac
        )
        print(f"\n[SUCCESS] Brand new project scaffolded successfully at:")
        print(f"  --> {proj_dir}")
        print("\nProject Structure Created:")
        print(f"  ├── 00_project_charter.md (Custom Project Charter)")
        print(f"  ├── 00_project_brief.md   (Custom Project Brief)")
        print(f"  ├── project_config.json   (Project Settings)")
        print(f"  ├── raw_csv/              (Starter Dim_WBS, Dim_Date, Fact_EVM, Fact_VOR, Fact_Risk)")
        print(f"  └── reports/              (Output analytical reports)")
    except Exception as e:
        print(f"[ERROR] Failed to scaffold project: {e}")

def list_all_projects():
    print("\n" + "=" * 80)
    print("📁 REGISTERED PROJECTS IN MULTI-PROJECT HUB")
    print("=" * 80)
    projects_dir = BASE_DIR / "projects"
    if not projects_dir.exists():
        print("[INFO] No projects registered in projects/ folder yet.")
        return
    
    subdirs = [p for p in projects_dir.iterdir() if p.is_dir()]
    if not subdirs:
        print("[INFO] No subdirectories in projects/ folder.")
        return
        
    print(f"{'Folder Name':<32} {'Project Name / ID':<40} {'Status':<15}")
    print("-" * 87)
    for p in subdirs:
        meta_file = p / "project_config.json"
        if not meta_file.exists():
            meta_file = p / "project_meta.json"
        
        if meta_file.exists():
            try:
                with open(meta_file, "r", encoding="utf-8") as f:
                    meta = json.load(f)
                    p_id = meta.get("project_id", "N/A")
                    p_name = meta.get("project_name", p.name)
                    print(f"{p.name:<32} {p_name[:38]:<40} [CONFIGURED]")
            except Exception:
                print(f"{p.name:<32} {'(Custom Project Directory)':<40} [ACTIVE]")
        else:
            print(f"{p.name:<32} {'(Custom Project Directory)':<40} [ACTIVE]")
    print("-" * 87)

def view_ifrs_summary():
    ifrs_path = BASE_DIR / "agentic" / "ifrs.md"
    if ifrs_path.exists():
        print("\n" + "=" * 80)
        print("📑 IFRS & PROJECT CONTROLS GOVERNANCE SUMMARY")
        print("=" * 80)
        with open(ifrs_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            for line in lines[:55]:
                print(line, end="")
        print("\n[Full text available at: agentic/ifrs.md]")

def view_service_guide():
    guide_path = BASE_DIR / "agentic" / "17_powerbi_service_dashboard_guide.md"
    if guide_path.exists():
        print("\n" + "=" * 80)
        print("📌 POWER BI SERVICE DASHBOARD PINNING GUIDE")
        print("=" * 80)
        with open(guide_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            for line in lines[:50]:
                print(line, end="")
        print("\n[Full text available at: agentic/17_powerbi_service_dashboard_guide.md]")

def launch_web_portal():
    html_file = BASE_DIR / "index.html"
    print(f"\n>>> Opening {html_file.name} in your default Web Browser...")
    import webbrowser
    webbrowser.open(html_file.as_uri())
    print("[OK] Interactive Web Portal opened successfully.")

def main():
    while True:
        print_header()
        print_menu()
        choice = input("\nEnter your selection [0-10]: ").strip()
        
        if choice == "1":
            run_script("agentic/00_master_audit_and_run_all.py", "Master Pipeline Audit & Build")
            input("\nPress Enter to return to menu...")
        elif choice == "2":
            launch_pbip()
            input("\nPress Enter to return to menu...")
        elif choice == "3":
            interactive_new_project()
            input("\nPress Enter to return to menu...")
        elif choice == "4":
            run_script("agentic/16_generate_project_brief_report.py", "Project Brief Generator")
            run_script("agentic/15_export_stakeholder_charter_reports.py", "Stakeholder Charter Exporter")
            input("\nPress Enter to return to menu...")
        elif choice == "5":
            run_script("agentic/11_sync_pbip.py", "TMDL Semantic Model Sync & BPA Gateway")
            input("\nPress Enter to return to menu...")
        elif choice == "6":
            run_script("agentic/08_data_profile_audit.py", "Data Profile & Referential Integrity Audit")
            input("\nPress Enter to return to menu...")
        elif choice == "7":
            view_ifrs_summary()
            input("\nPress Enter to return to menu...")
        elif choice == "8":
            list_all_projects()
            input("\nPress Enter to return to menu...")
        elif choice == "9":
            view_service_guide()
            input("\nPress Enter to return to menu...")
        elif choice == "10":
            launch_web_portal()
            input("\nPress Enter to return to menu...")
        elif choice == "0":
            print("\nExiting AI Agentic PMO Control Center. Goodbye Frank!")
            break
        else:
            print("[WARN] Invalid option selected. Please select 0-10.")
            time.sleep(1)

if __name__ == "__main__":
    main()

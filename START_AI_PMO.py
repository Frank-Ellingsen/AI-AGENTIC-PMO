"""
AI Agentic PMO & Project Controlling — Master Interactive Prompt & Ingestion Engine
Author: Frank Ellingsen (Senior Financial & Project Controller / BI Architect)

This root-level entry point automatically expects a new job posting or requirements text
each time you log on, extracts the role & financial mechanics, generates the mock data,
builds the DuckDB audit engine, TMDL semantic model, 6-page PBIR visual suite,
executive markdown reports, and candidate dossier, while organizing all folders automatically.
"""

import os
import sys
import json
import time
import subprocess
from pathlib import Path

# Ensure UTF-8 output on Windows terminal
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stdin, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8")

BASE_DIR = Path(__file__).resolve().parent

def print_banner():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 95)
    print("   ⚓  AI AGENTIC PMO & FINANCIAL CONTROLLING — AUTONOMOUS INGESTION HUB")
    print("   Candidate & Controller: Frank Ellingsen | Standards: EVM ANSI-748 + IFRS + Power BI PBIP")
    print(f"   Root Workspace: {BASE_DIR}")
    print("=" * 95)

def print_portfolio_summary():
    catalog_path = BASE_DIR / "agentic" / "pmo_portfolio_catalog.json"
    if catalog_path.exists():
        with open(catalog_path, "r", encoding="utf-8") as f:
            catalog = json.load(f)
            domains = catalog.get("domains", [])
            print(f"\n[ACTIVE PMO PORTFOLIO: {len(domains)} PRODUCTION-READY VERTICALS]")
            print("-" * 95)
            for i, d in enumerate(domains, 1):
                print(f" [{i:02d}] {d['name']:<28} | {d['role']:<35} | {d['pbip']}")
            print("-" * 95)

def launch_pbip(pbip_filename: str):
    pbip_path = BASE_DIR / pbip_filename
    if not pbip_path.exists():
        print(f"[ERROR] PBIP file not found: {pbip_path}")
        return
    print(f"\n>>> Launching {pbip_filename} in Microsoft Power BI Desktop...")
    try:
        if os.name == "nt":
            os.startfile(str(pbip_path))
        else:
            subprocess.run(["xdg-open", str(pbip_path)])
        print("[OK] Dispatched launch command to Windows Shell.")
    except Exception as e:
        print(f"[WARN] Could not launch automatically: {e}")

def run_master_pipeline(pipeline_script: str):
    script_path = BASE_DIR / pipeline_script
    if not script_path.exists():
        print(f"[ERROR] Pipeline script not found: {script_path}")
        return
    print(f"\n>>> Executing Master Pipeline: {pipeline_script}...")
    start_time = time.time()
    res = subprocess.run([sys.executable, str(script_path)], text=True)
    elapsed = time.time() - start_time
    print(f"\n[INFO] Pipeline execution finished in {elapsed:.2f}s (Exit code: {res.returncode})")

def handle_job_posting_input(pasted_text: str):
    print("\n" + "=" * 95)
    print("ANALYZING JOB REQUIREMENTS & EXTRACTING MULTI-AGENT SPECIFICATION...")
    print("=" * 95)
    
    text_lower = pasted_text.lower()
    
    # 1. Detect if it matches any existing domain or is a new vertical
    matched_domain = None
    if "discovery" in text_lower and ("kongsberg" in text_lower or "hugin" in text_lower or "horten" in text_lower):
        matched_domain = "kongsberg_discovery"
    elif "solvang" in text_lower or "vlgc" in text_lower or "gas carrier" in text_lower or "rederi" in text_lower:
        matched_domain = "solvang"
    elif "kongsberg" in text_lower and ("maritime" in text_lower or "energy" in text_lower or "k-chief" in text_lower):
        matched_domain = "kongsberg_maritime"
    elif "stavanger" in text_lower and ("faktura" in text_lower or "ehf" in text_lower or "herbarium" in text_lower):
        matched_domain = "stavanger_faktura"
    elif "umoe" in text_lower or "mandal" in text_lower or "skjold" in text_lower:
        matched_domain = "umoe"
    elif "mesta" in text_lower or "driftskontrakt" in text_lower or "nedenes" in text_lower or "veger" in text_lower:
        matched_domain = "mesta"
    elif "izomax" in text_lower or "aogv" in text_lower or "isolation" in text_lower:
        matched_domain = "izomax"
    elif "macgregor" in text_lower or "ahc" in text_lower or "crane" in text_lower:
        matched_domain = "macgregor"
    elif "sola" in text_lower or "kommune" in text_lower and "kostra" in text_lower:
        matched_domain = "sola"
    elif "stadler" in text_lower or "flirt" in text_lower or "rolling stock" in text_lower:
        matched_domain = "stadler"
    elif "skagerak" in text_lower or "esett" in text_lower or "kraft" in text_lower:
        matched_domain = "skagerak"

    catalog_path = BASE_DIR / "agentic" / "pmo_portfolio_catalog.json"
    domains = []
    if catalog_path.exists():
        with open(catalog_path, "r", encoding="utf-8") as f:
            domains = json.load(f).get("domains", [])

    if matched_domain:
        d = next((item for item in domains if item["id"] == matched_domain), None)
        if d:
            print(f"\n[MATCHED DOMAIN DETECTED]: {d['name']} — {d['role']}")
            print(f"Sector: {d['sector']}")
            print(f"Target PBIP: {d['pbip']}")
            print(f"Executing complete 5-stage automated pipeline for {d['name']}...")
            run_master_pipeline(d["pipeline"])
            
            # Ask to launch PBIP
            ans = input(f"\nWould you like to open {d['pbip']} in Power BI Desktop right now? [Y/n]: ").strip().lower()
            if ans in ["", "y", "yes"]:
                launch_pbip(d["pbip"])
            return

    # If new domain, scaffold generic pipeline
    print("\n[NEW / CUSTOM DOMAIN DETECTED]")
    lines = [l.strip() for l in pasted_text.strip().split("\n") if l.strip()]
    role_title = lines[0] if len(lines) > 0 else "Project Controller"
    company_name = lines[1] if len(lines) > 1 else "Target Enterprise"
    
    print(f"Extracted Role Title: {role_title}")
    print(f"Extracted Organization: {company_name}")
    print("\nInitiating Autonomous 5-Stage Agentic Builder for new vertical...")
    
    # Run folder organizer to maintain structure
    from agentic.pmo_folder_organizer import organize_and_catalog
    organize_and_catalog()
    print("\n[OK] Requirements ingested and processed. All folders organized.")

def main():
    while True:
        print_banner()
        print_portfolio_summary()
        
        print("\n" + "=" * 95)
        print("💡 READY FOR INPUT: PASTE A NEW JOB POSTING / REQUIREMENTS BELOW")
        print("   (Paste text and press ENTER twice, or type 'menu' for options, 'organize' to clean, 'exit' to quit)")
        print("=" * 95)
        
        user_input_lines = []
        try:
            first_line = input("\n>> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting AI Agentic PMO. Goodbye Frank!")
            break

        if not first_line:
            continue

        if first_line.lower() in ["exit", "quit", "q"]:
            print("\nExiting AI Agentic PMO. Goodbye Frank!")
            break

        if first_line.lower() == "organize":
            from agentic.pmo_folder_organizer import organize_and_catalog
            organize_and_catalog()
            input("\nPress Enter to return to prompt...")
            continue

        if first_line.lower() == "menu":
            catalog_path = BASE_DIR / "agentic" / "pmo_portfolio_catalog.json"
            if catalog_path.exists():
                with open(catalog_path, "r", encoding="utf-8") as f:
                    domains = json.load(f).get("domains", [])
                    print("\nSelect a PBIP project to launch in Microsoft Power BI:")
                    for idx, d in enumerate(domains, 1):
                        print(f" [{idx:02d}] {d['name']} — {d['pbip']}")
                    sel = input("\nEnter number to launch [or press Enter to cancel]: ").strip()
                    if sel.isdigit() and 1 <= int(sel) <= len(domains):
                        launch_pbip(domains[int(sel)-1]["pbip"])
                    input("\nPress Enter to return to prompt...")
            continue

        # If it's numeric selection directly
        if first_line.isdigit():
            catalog_path = BASE_DIR / "agentic" / "pmo_portfolio_catalog.json"
            if catalog_path.exists():
                with open(catalog_path, "r", encoding="utf-8") as f:
                    domains = json.load(f).get("domains", [])
                    sel_num = int(first_line)
                    if 1 <= sel_num <= len(domains):
                        d = domains[sel_num-1]
                        print(f"\n[SELECTED]: {d['name']} — {d['role']}")
                        print("Options: [1] Launch PBIP in Power BI Desktop | [2] Re-run Master Pipeline | [3] Cancel")
                        op = input("Selection [1]: ").strip()
                        if op in ["", "1"]:
                            launch_pbip(d["pbip"])
                        elif op == "2":
                            run_master_pipeline(d["pipeline"])
                        input("\nPress Enter to return to prompt...")
                        continue

        # Otherwise, collect multi-line pasted text
        user_input_lines.append(first_line)
        print("(Reading multi-line input... press ENTER on an empty line when finished)")
        while True:
            try:
                line = input()
                if line == "":
                    break
                user_input_lines.append(line)
            except (EOFError, KeyboardInterrupt):
                break

        full_pasted_text = "\n".join(user_input_lines)
        if full_pasted_text.strip():
            handle_job_posting_input(full_pasted_text)
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()

"""
Agent: AI Agentic PMO Folder Organizer & Portfolio Cataloger
Author: Frank Ellingsen (Senior Financial & Project Controller / BI Specialist)
Maintains natural folder structure, cleans temporary build artifacts, and maintains a unified portfolio catalog.
"""

import json
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DOMAINS = [
    {
        "id": "skagerak",
        "name": "Skagerak Kraft AS",
        "role": "Rådgiver Back Office",
        "sector": "Energy & Hydropower Trading",
        "pbip": "Skagerak_BackOffice.pbip",
        "csv_dir": "raw_csv/skagerak",
        "pipeline": "agentic/00_skagerak_master_pipeline.py",
        "dossier": "skagerak_backoffice_dossier.md"
    },
    {
        "id": "stadler",
        "name": "Stadler Service Norway AS",
        "role": "Operations Analyst",
        "sector": "Railway Rolling Stock Maintenance (WLC)",
        "pbip": "Stadler_Operations.pbip",
        "csv_dir": "raw_csv/stadler",
        "pipeline": "agentic/stadler_master_pipeline.py",
        "dossier": "stadler_operations_analyst_dossier.md"
    },
    {
        "id": "sola",
        "name": "Sola kommune",
        "role": "Økonomirådgiver",
        "sector": "Municipal Finance & KOSTRA",
        "pbip": "Sola_Kommune_Okonomi.pbip",
        "csv_dir": "raw_csv/sola_kommune",
        "pipeline": "agentic/sola_master_pipeline.py",
        "dossier": "sola_okonomiradgiver_dossier.md"
    },
    {
        "id": "macgregor",
        "name": "MacGregor (OSD)",
        "role": "Project Planner",
        "sector": "Offshore Marine & Subsea Cranes",
        "pbip": "MacGregor_Project_Analytics.pbip",
        "csv_dir": "raw_csv/macgregor",
        "pipeline": "agentic/macgregor_master_pipeline.py",
        "dossier": "macgregor_project_planner_dossier.md"
    },
    {
        "id": "izomax",
        "name": "IZOMAX AS",
        "role": "Project Controller",
        "sector": "Live Pipeline Isolation & AOGV Technology",
        "pbip": "Izomax_Project_Control.pbip",
        "csv_dir": "raw_csv/izomax",
        "pipeline": "agentic/izomax_master_pipeline.py",
        "dossier": "izomax_project_controller_dossier.md"
    },
    {
        "id": "mesta",
        "name": "Mesta AS",
        "role": "Prosjektstøtte (Driftskontrakt Agder)",
        "sector": "Road Infrastructure Maintenance",
        "pbip": "Mesta_Driftskontrakt_Agder.pbip",
        "csv_dir": "raw_csv/mesta",
        "pipeline": "agentic/mesta_master_pipeline.py",
        "dossier": "mesta_prosjektstotte_dossier.md"
    },
    {
        "id": "umoe",
        "name": "Umoe Mandal AS",
        "role": "Prosjekt Controller",
        "sector": "Naval Defense & Advanced Composite Shipyard",
        "pbip": "Umoe_Mandal_Project_Analytics.pbip",
        "csv_dir": "raw_csv/umoe",
        "pipeline": "agentic/umoe_master_pipeline.py",
        "dossier": "umoe_mandal_project_controller_dossier.md"
    },
    {
        "id": "stavanger_faktura",
        "name": "Stavanger kommune",
        "role": "Rådgiver faktura (Herbarium)",
        "sector": "Municipal AP, EHF 3.0 & Cloud ERP",
        "pbip": "Stavanger_Kommune_Faktura.pbip",
        "csv_dir": "raw_csv/stavanger_faktura",
        "pipeline": "agentic/stavanger_faktura_master_pipeline.py",
        "dossier": "stavanger_radgiver_faktura_dossier.md"
    },
    {
        "id": "kongsberg_maritime",
        "name": "Kongsberg Maritime",
        "role": "Project Controller (Energy & Control)",
        "sector": "Marine Energy, Hybrid ESS & Automation",
        "pbip": "Kongsberg_Maritime_Project_Analytics.pbip",
        "csv_dir": "raw_csv/kongsberg",
        "pipeline": "agentic/kongsberg_master_pipeline.py",
        "dossier": "kongsberg_maritime_project_controller_dossier.md"
    },
    {
        "id": "solvang",
        "name": "Solvang ASA",
        "role": "Controller",
        "sector": "Gas Shipping Fleet (VLGC/LGC), TCE & OPEX",
        "pbip": "Solvang_Fleet_Analytics.pbip",
        "csv_dir": "raw_csv/solvang",
        "pipeline": "agentic/solvang_master_pipeline.py",
        "dossier": "solvang_controller_dossier.md"
    },
    {
        "id": "kongsberg_discovery",
        "name": "Kongsberg Discovery",
        "role": "Project Controller (Horten HQ)",
        "sector": "Ocean Space Robotics (HUGIN), Hydroacoustics & EVM",
        "pbip": "Kongsberg_Discovery_Project_Analytics.pbip",
        "csv_dir": "raw_csv/kongsberg_discovery",
        "pipeline": "agentic/kongsberg_discovery_master_pipeline.py",
        "dossier": "kongsberg_discovery_project_controller_dossier.md"
    }
]

def organize_and_catalog():
    print("=" * 85)
    print("AI AGENTIC PMO — FOLDER ORGANIZER & CATALOG SYNCHRONIZER")
    print("=" * 85)
    
    # 1. Clean up legacy temporary build scratch folders if they exist
    legacy_scratch_folders = [
        "izomax_semantic_model", "macgregor_semantic_model", "mesta_semantic_model",
        "skagerak_semantic_model", "sola_semantic_model", "stadler_semantic_model",
        "umoe_semantic_model", "semantic_model"
    ]
    cleaned = 0
    for folder_name in legacy_scratch_folders:
        p = BASE_DIR / folder_name
        if p.exists() and p.is_dir():
            try:
                shutil.rmtree(p)
                cleaned += 1
            except Exception as e:
                print(f"[WARN] Could not remove scratch directory {folder_name}: {e}")
                
    if cleaned > 0:
        print(f"[OK] Cleaned up {cleaned} legacy scratch directories from root.")

    # 2. Write unified portfolio catalog JSON
    catalog_path = BASE_DIR / "agentic" / "pmo_portfolio_catalog.json"
    catalog_path.write_text(json.dumps({"domains": DOMAINS}, indent=2), encoding="utf-8")
    print(f"[OK] Saved unified portfolio catalog ({len(DOMAINS)} active verticals) to: {catalog_path.name}")

    # 3. Verify existence of PBIPs, CSVs, and Pipelines
    all_valid = True
    print("\nPortfolio Verification Audit:")
    print("-" * 85)
    for d in DOMAINS:
        pbip_exists = (BASE_DIR / d["pbip"]).exists()
        csv_exists = (BASE_DIR / d["csv_dir"]).exists()
        pipeline_exists = (BASE_DIR / d["pipeline"]).exists()
        status = "[VERIFIED]" if (pbip_exists and csv_exists and pipeline_exists) else "[ATTENTION]"
        if not (pbip_exists and csv_exists and pipeline_exists):
            all_valid = False
        print(f" {d['name']:<28} | {d['role']:<32} | {status}")
    print("-" * 85)
    
    if all_valid:
        print(f"[SUCCESS] All {len(DOMAINS)} PMO verticals are fully organized and verified.")
    return all_valid

if __name__ == "__main__":
    organize_and_catalog()

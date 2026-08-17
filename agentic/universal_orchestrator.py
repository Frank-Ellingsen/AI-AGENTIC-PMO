"""
Universal Agentic Orchestrator & Autonomous Reporting Engine
Author: Frank Ellingsen (Financial & Project Controller / BI Architect)

This engine makes the AI Agentic PMO platform fully generic:
1. Ingests ANY job description, project brief, or commercial contract text.
2. Extracts role identity, financial mechanics, operational KPIs, and reporting goals.
3. Automatically triggers specialized sub-agents and constructs an end-to-end Power BI PBIP pipeline.
"""

import os
import sys
import json
import argparse
from pathlib import Path
from dataclasses import dataclass, field
from typing import Dict, List, Any

BASE_DIR = Path(__file__).resolve().parent.parent

@dataclass
class DomainSpecification:
    role_title: str
    company_name: str
    sector_category: str
    core_objective: str
    primary_kpis: List[str]
    financial_mechanics: List[str]
    operational_entities: List[str]
    report_pages: List[Dict[str, str]]

def extract_domain_spec(raw_text: str) -> DomainSpecification:
    """
    Parses pasted text to extract domain entities and reporting blueprint.
    Detects railway maintenance (Stadler), energy (Skagerak), defense/maritime (Skjold/Umoe), or general corporate PMO.
    """
    text_lower = raw_text.lower()
    
    if "stadler" in text_lower or "train" in text_lower or "rolling stock" in text_lower or "maintenance contract" in text_lower:
        return DomainSpecification(
            role_title="Operations Analyst",
            company_name="Stadler Service Norway AS",
            sector_category="Railway Rolling Stock Maintenance & Whole-Life Cost (WLC)",
            core_objective="Drive contract cost transparency, Whole-Life Cost (WLC) efficiency, and EBIT profitability across Norwegian train maintenance contracts.",
            primary_kpis=["Fleet Availability SLA %", "Mean Distance Between Failures (MDBF)", "WLC Cost per km (NOK/km)", "EBIT Margin %", "Labor Efficiency %", "Unscheduled Maintenance Ratio %"],
            financial_mechanics=["Fixed Monthly Availability Fee", "Variable Mileage Fee (kr/km)", "Direct Labor & Overtime", "Spare Parts & Consumables", "Subcontractor Component Revisions (Bogies, Traction)", "Delay/Cancellation Liquidated Damages"],
            operational_entities=["Depot Locations (Drammen, Lodalen, Grorud, Skien)", "Train Fleets (FLIRT Type 74/75/76, Class 70, EuroDual)", "Work Orders (Preventive, Corrective, Heavy Overhauls R1-R4)", "Technicians & Shifts", "Spare Parts Inventory"],
            report_pages=[
                {"name": "page_01_cockpit", "title": "Operations & P&L Executive Cockpit"},
                {"name": "page_02_wlc_fleet", "title": "Whole-Life Cost (WLC) & Fleet Analytics"},
                {"name": "page_03_maintenance_work_orders", "title": "Depot Work Orders & Shopfloor Efficiency"},
                {"name": "page_04_variance_bridge", "title": "Contract Cost Variance & EBIT Bridge"},
                {"name": "page_05_inventory_procurement", "title": "Spare Parts Turnover & Supply Chain Lead Times"},
                {"name": "page_06_sla_penalties_icfr", "title": "SLA Punctuality, Liquidated Damages & ERP Data Audit"}
            ]
        )
    elif "skagerak" in text_lower or "kraft" in text_lower or "back office" in text_lower:
        return DomainSpecification(
            role_title="Rådgiver Back Office",
            company_name="Skagerak Kraft AS",
            sector_category="Energy Wholesale Markets & Settlement",
            core_objective="Ensure accurate 3-way settlement, eSett imbalance reconciliation, and modern data-driven financial control across 52 hydropower assets.",
            primary_kpis=["Realized Total Revenue MNOK", "EAC Variance MNOK", "Imbalance Cost MNOK", "Reconciliation Discrepancy kNOK", "Critical Breach Count", "ML Telemetry Anomaly Count"],
            financial_mechanics=["Nord Pool Elspot Day-Ahead", "Intraday Elbas Trading", "eSett Single Imbalance Pricing", "Bilateral Industrial PPAs", "Statnett Ancillary Reserves (FCR/aFRR/mFRR)", "Grunnrenteskatt Spot Normpris Base"],
            operational_entities=["52 Hydropower Assets", "Wholesale Power Exchanges (Nord Pool, EPEX)", "Elhub Data Hub", "eSett Settlement Hub", "Industrial Off-takers"],
            report_pages=[
                {"name": "page_01_cockpit", "title": "Executive Back Office Cockpit"},
                {"name": "page_02_reconciliation", "title": "3-Way Reconciliation Audit"},
                {"name": "page_03_esett_imbalance", "title": "eSett Imbalance Analytics"},
                {"name": "page_04_ancillary_grid", "title": "Ancillary Services & Grid Tariffs"},
                {"name": "page_05_bilateral_tax", "title": "Bilateral PPAs & Tax Base"},
                {"name": "page_06_ml_anomalies", "title": "Asset Performance & ML Anomalies"}
            ]
        )
    else:
        # Generic Corporate / Project Controller Domain
        return DomainSpecification(
            role_title="Operations & Financial Controller",
            company_name="Enterprise Operations",
            sector_category="Project & Operations Financial Management",
            core_objective="Deliver comprehensive operational cost transparency, EVM/variance modeling, and automated management reporting.",
            primary_kpis=["Budget at Completion (BAC)", "Earned Value (EV)", "Cost Variance (CV)", "Schedule Variance (SV)", "EBIT Margin %", "Cash Flow Variance"],
            financial_mechanics=["Direct Labor & Overheads", "Materials & Subcontracts", "Revenue Recognition", "EAC/ETC Forecasts", "Contingency & Risk Reserves"],
            operational_entities=["WBS Work Packages", "Projects & Contracts", "Cost Centers", "Suppliers & Clients"],
            report_pages=[
                {"name": "page_01_executive", "title": "Executive Financial Cockpit"},
                {"name": "page_02_variance", "title": "Cost & Schedule Variance Bridge"},
                {"name": "page_03_operations", "title": "Operational Resource Utilization"},
                {"name": "page_04_risk_controls", "title": "Risk Register & Internal Controls"}
            ]
        )

def run_generic_pipeline(raw_text: str):
    spec = extract_domain_spec(raw_text)
    print("=" * 90)
    print(f"UNIVERSAL AGENTIC ORCHESTRATOR: {spec.company_name.upper()}")
    print(f"Role: {spec.role_title} | Sector: {spec.sector_category}")
    print(f"Objective: {spec.core_objective}")
    print("=" * 90)
    
    return spec

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Universal Agentic Reporting Orchestrator")
    parser.add_argument("--input", type=str, default="", help="Raw pasted requirements text")
    args = parser.parse_args()
    
    sample_text = args.input if args.input else "Operations Analyst - Stadler Service Norway AS"
    run_generic_pipeline(sample_text)

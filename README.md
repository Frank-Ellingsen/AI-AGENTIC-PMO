# AI Agentic PMO — Earned Value Management (EVM) & Controls Platform
### Skjold-Class Maritime Defense Project Controls & Fabric Direct Lake Architecture

> **Independent portfolio build.** Not commissioned by, affiliated with or endorsed by the Royal Norwegian Navy, the Skjold-class programme or its suppliers. Figures are for demonstration only. Part of the [data_frank portfolio](https://frank-ellingsen.github.io/datafrank.github.io/).

---

## 🧭 Executive Overview

The **AI Agentic PMO** is an enterprise-grade Project Controls and Business Intelligence platform built for complex, high-consequence defense and maritime engineering programs (modeled after the Royal Norwegian Navy **Skjold-Class Corvette / MTB Lifetime Extension & Upgrade Program**). 

The platform provides end-to-end Earned Value Management (EVM), baseline budget tracking ($BAC$), rolling actuals reconciliation ($AC$), schedule performance ($SPI, SV$), cost efficiency ($CPI, CV$), claims/variations governance ($VOR$), and $5 \times 5$ qualitative/quantitative risk exposure management ($EMV$).

---

## 📋 Project Charter Baseline

| Charter Attribute | Specification & Project Controls Baseline |
| :--- | :--- |
| **Project Name** | **Skjold-Class Corvette / Stealth Fast Patrol MTB Lifetime Extension & Upgrade Program** |
| **Project Manager** | **Frank Ellingsen** (Lead Project Controller & Delivery Lead) |
| **Project Sponsor** | **Royal Norwegian Navy (Sjøforsvaret)** / **Forsvarsmateriell (FMA)** |
| **Contractor / Shipyard** | **Umoe Mandal AS**, Mandal, Norway |
| **Project Timeline** | **2025-01-31 to 2026-12-31** (Active Accounting Status Date: **2026-06-30**, Month 18 of 24) |
| **Budget / Cost Estimate** | **BAC: 766.0M NOK** (766,000,000 NOK) \| **Approved VOR: +17.65M NOK** \| **Adjusted BAC: 783.65M NOK** \| **EAC: 805.53M NOK** |
| **Business Case** | Operational life extension, stealth signature suppression, and combat sensor modernization for Skjold-class corvettes to maintain littoral superiority through 2035+. Refit delivers ~80% naval combat capability at <25% of new replacement build cost (~3.5B NOK/hull). |
| **Program Scope** | 8 WBS Level-1 packages (19 Work Packages): FRP Carbon Sandwich Hull, Gas Turbines/Waterjets, SES Lift Skirts, 3D Radar Mast & Kongsberg CMS Tactical Integration, NSM Missile Launchers, IAS Automation, HVAC/CBRN, and HAT/SAT Sea Trials. |
| **Milestone Schedule** | **11 Gateway Milestones:** M01 Kickoff (2025-01) [DONE], M02 Naval Arch Freeze (2025-04) [DONE], M03 Carbon Infusion (2025-07) [DONE], M04 Lift Skirts (2025-10) [DONE], M05 Gas Turbines (2026-01) [DONE], M06 3D Radar (2026-03) [DONE], M07 Status Cut-off (2026-06) [ACTIVE], M08 CMS & Cyber Accreditation (2026-08) [UPCOMING], M09 HAT Dock Tests (2026-10) [UPCOMING], M10 SAT Sea Trials >45kt (2026-11) [UPCOMING], M11 Navy Handover (2026-12) [UPCOMING]. |
| **Team Members & CAMs** | **Leadership & Control Account Managers (CAMs):**<br/>• **Frank Ellingsen**: Project Manager & Lead Project Controller / PMO QA (WP-101)<br/>• **Torill Aas**: Lead Naval Architect & Structural Engineering CAM (WP-102)<br/>• **Henrik Dale**: Composite Hull, Bulkheads & Superstructure CAM (WP-201–203)<br/>• **Eirik Berg**: Mechanical & SES Lift Systems CAM (WP-301–302)<br/>• **Astrid Solberg**: Propulsion, Gas Turbines & Waterjets CAM (WP-401–403)<br/>• **Martin Lie**: Electrical, Automation & IAS Cyber CAM (WP-501–502)<br/>• **Silje Moen**: Combat Systems, 3D Radar & NSM Missiles CAM (WP-601–603)<br/>• **Tore Hansen**: Outfitting, Auxiliary Systems, HAT & SAT Trials CAM (WP-701–802)<br/>• **Commodore / FMA Lead**: Project Sponsor Representative (Steering Committee) |
| **Risk & Issues** | 4 Active Program Risks (**12.40M NOK active EMV**): RSK-003 CMS bus latency (4.9M EMV), RSK-005 Waterjet cavitation (4.5M EMV), RSK-006 Cyber accreditation (1.5M EMV), RSK-007 Sea state trials (1.5M EMV). Active Issues: Cost Variance: **-33.00M NOK** ($CPI = 0.951$); Schedule Variance: **-126.73M NOK** ($SPI = 0.835$). |
| **Strategic Goals** | 1. Deliver modernized stealth fast patrol craft on spec within 805.5M NOK EAC envelope.<br/>2. Achieve verified sprint speed >45 knots with minimized cavitation.<br/>3. 100% compliance with NATO STANAG 4774 cybersecurity and NSM standards.<br/>4. Fleet handover to Royal Norwegian Navy before December 31, 2026. |
| **Key Dependencies** | Critical Path: Carbon Hull Infusion & Curing $\rightarrow$ Gas Turbine Lowering $\rightarrow$ 3D Radar Mast & Kongsberg CMS Bus Integration $\rightarrow$ IAS Network Accreditation (NSM) $\rightarrow$ Harbor (HAT) & Sea Acceptance (SAT) Commissioning. Key partners: Kongsberg Defence & Aerospace, Rolls-Royce OEM, NSM, SINTEF Ocean. |

---

## 🏗️ Architecture & Technical Stack

```
                                      AI AGENTIC PMO ARCHITECTURE
  
       ┌──────────────────────────────────────────────────────────────────────────────────┐
       │                             RAW CSV INGESTION LAYER                              │
       │  • Dim_Date.csv  • Dim_WBS.csv  • Fact_EVM.csv  • Fact_VOR.csv  • Fact_Risk.csv  │
       └────────────────────────────────────────┬─────────────────────────────────────────┘
                                                │
                                                ▼
       ┌──────────────────────────────────────────────────────────────────────────────────┐
       │                   LOCAL RECONCILIATION & VALIDATION (DuckDB)                     │
       │      • Mathematical Integrity Verification (BAC = 766.0M NOK, EV, PV, AC)        │
       │      • Zero-loss data transformations & Delta Lake parity audits                 │
       └────────────────────────────────────────┬─────────────────────────────────────────┘
                                                │
                                                ▼
       ┌──────────────────────────────────────────────────────────────────────────────────┐
       │                    FABRIC DIRECT LAKE / PBIP SEMANTIC MODEL                      │
       │      • TMDL Model Definition (PMO_Model.SemanticModel)                           │
       │      • 92 Governed DAX Measures across 8 Standard Display Folders                │
       │      • Automated Best Practice Analyzer (BPA) Gateway: 4/4 Rules Passed          │
       └────────────────────────────────────────┬─────────────────────────────────────────┘
                                                │
                                                ▼
       ┌──────────────────────────────────────────────────────────────────────────────────┐
       │                 ENHANCED PBIR REPORT & STAKEHOLDER DASHBOARDS                    │
       │      • 1 Dedicated Project Charter Dashboard (Section_00_Project_Charter)        │
       │      • 8 Dedicated Stakeholder Dashboards + 1 Service Pinning Hub (134 Visuals)  │
       │      • 2 Drillthrough Deep-Dive Canvases (CAM & WBS Task Level)                  │
       │      • 4 Contextual Micro-Tooltip Pages (EVM, Cost/VOR, Risk, WBS)               │
       │      • Edward Tufte High Data-Ink Theme (Steel Blue / Safety Orange / Muted Red) │
       │      • Active Status Date Demarcation Line (2026-06 / June 30, 2026)             │
       └──────────────────────────────────────────────────────────────────────────────────┘
```

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Project Charter & Brief** | Markdown & PBIR | Formal charter baseline ([`agentic/00_project_charter.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/00_project_charter.md)) & Executive Project Brief ([`agentic/00_project_brief.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/00_project_brief.md)). |
| **IFRS Accounting Governance** | IFRS 15, IAS 37/16/38 | Financial compliance framework ([`agentic/ifrs.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/ifrs.md)) for revenue recognition, cost capitalization, and risk provisions. |
| **Service Dashboard & Alerts**| Power BI Service | Pin-to-dashboard visual tiles & automated data-driven alerts ([`agentic/17_powerbi_service_dashboard_guide.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/17_powerbi_service_dashboard_guide.md)). |
| **Data Engine** | DuckDB & SQLite | Local-first, high-throughput analytical query engine for pre-flight data auditing. |
| **Semantic Modeling** | TMDL (Tabular Model Definition Language) | Git-integrated semantic model with granular table, relationship, and measure definitions. |
| **Report Definition** | Enhanced PBIR (Power BI Enhanced Report) | Granular JSON visual container architecture enabling multi-agent development and CI/CD. |
| **BI Frontend** | Microsoft Power BI Desktop (PBIP) | 16-page dashboard suite with Project Charter, drillthrough, micro-tooltips, and custom theme styling. |
| **CI/CD & Governance** | Azure DevOps YAML & Python BPA | Automated model linting and verification against Fabric Direct Lake standards. |

---

## 📊 Star Schema Semantic Model (ERD)

Strict **1:N single-directional relationships** from dimension tables to fact tables ensure maximum query performance and Direct Lake optimization without circular dependencies.

```
                           ┌────────────────────────────┐
                           │          Dim_Date          │
                           ├────────────────────────────┤
                           │ PK: Date_Key (Int64)       │
                           │     Date (DateTime)        │
                           │     Year_Month (String)    │
                           │     Month_Name (String)    │
                           │     Quarter (String)       │
                           └──────────────┬─────────────┘
                                          │ 1
                                          │
            ┌─────────────────────────────┼─────────────────────────────┐
            │ *                           │ *                           │ *
┌───────────▼──────────────┐ ┌────────────▼─────────────┐ ┌─────────────▼────────────┐
│    Fact_EVM_Periodic     │ │  Fact_Change_Request_VOR │ │    Fact_Risk_Register    │
├──────────────────────────┤ ├──────────────────────────┤ ├──────────────────────────┤
│ FK: Date_Key             │ │ FK: Date_Key             │ │ FK: Date_Key             │
│ FK: Task_ID              │ │ FK: Task_ID              │ │ FK: Task_ID              │
│     PV_Incremental       │ │     VOR_ID (PK)          │ │     Risk_ID (PK)         │
│     EV_Calculated        │ │     Cost_Impact_Approved │ │     Probability_Score    │
│     AC_Incremental       │ │     Cost_Impact_Claimed  │ │     Cost_Impact_Expected │
│     TBC                  │ │     Schedule_Impact_Days │ │     EMV                  │
└───────────▲──────────────┘ └────────────▲─────────────┘ └─────────────▲────────────┘
            │ *                           │ *                           │ *
            │                             │                             │
            └─────────────────────────────┼─────────────────────────────┘
                                          │
                                          │ 1
                           ┌──────────────┴─────────────┐
                           │          Dim_WBS           │
                           ├────────────────────────────┤
                           │ PK: Task_ID (String)       │
                           │     WBS_Code (String)      │
                           │     WBS_L1 (String)        │
                           │     WBS_L2 (String)        │
                           │     Task_Name (String)     │
                           │     CAM (String)           │
                           │     TBC (Double)           │
                           └────────────────────────────┘
```

---

## 📅 Project Timeline & Status Date

The accounting status and actuals recording boundary for the Skjold-Class MTB program is established at:

$$\mathbf{\text{Active Status Date: }} \mathbf{2026\text{-}06\text{-}30} \quad (\text{Period } \mathbf{2026\text{-}06})$$

```
  Project Kickoff                                    Active Status Date                               Baseline Finish
    (2025-01-31)                                        (2026-06-30)                                    (2026-12-31)
         │                                                   │                                               │
         ▼                                                   ▼                                               ▼
         ├───────────────────────────────────────────────────┼───────────────────────────────────────────────┤
         │              HISTORICAL ACTUALS (Months 1–18)     │            FORECAST HORIZON (Months 19–24)    │
         │  • Earned Value (EV):  639.27M NOK (83.5%)        │  • Planned Value Remaining:  126.73M NOK      │
         │  • Actual Cost (AC):   672.27M NOK (87.8%)        │  • Estimate to Complete:     133.26M NOK      │
         │  • Cost Variance (CV): -33.00M NOK (Over budget)  │  • Estimate at Completion:   805.53M NOK      │
         │  • Sched Variance (SV):-126.73M NOK (Delayed)     │  • Variance at Comp (VAC):   -39.53M NOK      │
         └───────────────────────────────────────────────────┴───────────────────────────────────────────────┘
```

---

## 🧮 Governed DAX Measure Suite (92 Measures)

Measures are segregated into **8 standardized display folders** inside the `_Measures` governance table in TMDL:

| Display Folder | Key Governed Measures | Descriptions & Purpose |
| :--- | :--- | :--- |
| **`01 – EVM Core`** | `PV_Cumulative`, `EV_Cumulative`, `AC_Cumulative`, `BAC`, `Physical_Progress_%`, `Planned_%` | Core cumulative EVM time-series integration using deterministic `CALCULATE(..., FILTER(ALL(Dim_Date)))`. |
| **`02 – Variances & Indices`** | `CV`, `SV`, `CPI`, `SPI`, `CV%`, `SV%`, `CV_Periodic`, `SV_Periodic`, `Cost_Variance_Status` | Mathematical efficiency indices and variance tracking against contractual baseline. |
| **`03 – Forecasting`** | `EAC`, `ETC`, `VAC`, `VAC%`, `TCPI_BAC`, `TCPI_EAC`, `EAC_vs_BAC_Variance` | Comprehensive forecasting models accounting for historical cost efficiency ($CPI$) and budget recovery ($TCPI$). |
| **`04 – Risk`** | `Total_EMV`, `Active_Risk_EMV`, `Active_Risks_Count`, `Max_Risk_Schedule_Delay_Days`, `Risk_Critical_Count` | Quantitative expected monetary value ($EMV = P \times I$) and schedule exposure. |
| **`05 – VOR Governance`** | `VOR_Total_Approved_Cost`, `VOR_Total_Claimed_Cost`, `Adjusted_BAC_with_VOR`, `VOR_Approval_Rate_%` | Contract variation orders, claims approval velocity, and authorized budget growth. |
| **`06 – RAG & Formatting`** | `CPI_RAG_Badge`, `SPI_RAG_Badge`, `VAC_RAG_Badge`, `Project_Health_Badge`, `Risk_Exposure_RAG_Badge` | Unicode status badges (🟢 🟡 🔴) and traffic-light indicators adhering to PMO thresholds. |
| **`07 – Schedule Dates`** | `WP_Planned_Start_Period`, `WP_Planned_Finish_Period`, `WP_Planned_Duration_Months`, `Total_Schedule_Slippage_Days` | Work breakdown schedule start/finish milestones and slippage duration metrics. |
| **`08 – KPIs`** | `Project_Charter_Name`, `Project_Charter_Manager`, `Project_Charter_Sponsor`, `Project_Charter_Timeline`, `Project_Charter_Budget_Summary`, `Project_Charter_Milestones_Summary`, `Project_Charter_Team_Summary`, `Project_Brief_Executive_Summary`, `Project_Brief_Recommendations`, `CV_Data_Label`, `SV_Data_Label`, `Variance_Dual_Data_Label`, `EVM_Status_Summary` | Project Charter & Brief metadata, milestone timeline, team leadership, direct chart labels, and executive headline strings. |

---

## 📱 Stakeholder Dashboard Suite (16 Pages)

The Power BI report is organized into **1 dedicated Project Charter page**, **8 primary stakeholder views**, **1 Power BI Service dashboard pinning hub**, **2 drillthrough investigation canvases**, and **4 contextual hover tooltips** (134 total PBIR visual containers):

```
PMO_Model.Report/definition/pages/
├── Section_00_Project_Charter/        --> 0. Project Charter & Governance Baseline
├── Section_01_Project_Director/      --> 1. Project Director / Executive Overview
├── Section_02_PMO_Controls/          --> 2. PMO & Project Controls EVM Deep-Dive
├── Section_03_Project_Manager/       --> 3. Project Manager & Construction Gantt Delivery
├── Section_04_Site_Manager/          --> 4. Site & Construction Field Execution
├── Section_05_Cost_Controller/       --> 5. Cost Controller & Budget Forecasting
├── Section_06_Subcontractor_CAM/     --> 6. Subcontractors & CAM Control Accounts
├── Section_07_Risk_Manager/          --> 7. Risk & 5x5 Exposure Governance
├── Section_08_Client_Owner/          --> 8. Client & Owner Governance
├── Section_09_Dashboard_Tiles/       --> 9. Pin to Dashboard Hub & Alerts (Power BI Service)
│
├── Drillthrough_CAM/                 --> CAM Deep-Dive Drillthrough Canvas (1280x720)
├── Drillthrough_WBS/                 --> WBS Work Package Drillthrough Canvas (1280x720)
│
├── Tooltip_EVM/                      --> EVM Period Hover Snapshot (320x240)
├── Tooltip_Cost/                     --> Cost & VOR Variance Snapshot (320x240)
├── Tooltip_Risk/                     --> Risk Exposure Hover Snapshot (320x240)
└── Tooltip_WBS/                      --> WBS Delivery Hover Snapshot (320x240)
```

---

## 🎨 Visual Design Standards (Edward Tufte & Construction EVM Theme)

The UI adheres strictly to **Edward Tufte's Data-Ink Maximization** and the **Construction EVM Theme** specification:

* **Direct Data Labeling:** Cost Variance ($CV$) and Schedule Variance ($SV$) values are rendered directly adjacent to time-series points rather than isolated in separate legends.
* **Zero Drop Shadows & Clean Borders:** Flat, border-radius 6px containers (`#D0D3D4`) with zero distracting gradients or decorative icons.
* **Muted Color Hierarchy:**
  * **Primary (Actuals / Spend):** Steel Blue (`#3A5F7D`)
  * **Secondary (Baseline Plan):** Light Grey (`#D0D3D4`)
  * **Milestone / Forecast:** Safety Orange (`#F57C00`)
  * **Variances / Critical Path:** Muted Red (`#C62828`)
  * **On Track / Health:** Forest Green (`#2E7D32`)
  * **Planned Value ($PV$):** Royal Blue (`#1E88E5`)

---

## 🛡️ Best Practice Analyzer (BPA) Gateway

The semantic model is gated by an automated Python Best Practice Analyzer ([`agentic/validate_bpa.py`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/validate_bpa.py)):

```
======================================================================
PMO-EVM SEMANTIC MODEL - BEST PRACTICE ANALYZER (BPA) GATEWAY
Target Model: PMO_Model (Direct Lake / Skjold-Class PMO)
======================================================================
[*] Parsed 92 DAX measures from _Measures.tmdl

[PASS] BPA-01: Direct Lake Optimization (0 calculated columns in fact tables)
[PASS] BPA-02: Display Folders Governance (All 92 measures mapped to standard 8 folders)
[PASS] BPA-03: Star Schema Relationship Integrity (Strict 1:N single-directional filtering)
[PASS] BPA-04: Metadata Documentation (100% of measures have complete descriptions)
----------------------------------------------------------------------
>>> ALL BPA RULES PASSED (4/4). Model is 100% compliant for Fabric promotion.
----------------------------------------------------------------------
```

---

## 🚀 Quick Start & Interactive Control Center

### 1. Launch the Interactive PMO Control Center (1-Click)
Run the root interactive wizard or double-click `start.bat`:
```powershell
# Launch interactive CLI menu
python pmo_wizard.py

# Or on Windows command line
.\start.bat
```

```
   ⚓  AI AGENTIC PMO & PROJECT CONTROLLING CONTROL CENTER
   Lead Project Controller: Frank Ellingsen | Standards: EVM ANSI-748 + IFRS + Fabric
   Active Workspace: C:\Users\frank\Desktop\AI Agentic PMO
============================================================================================
[MAIN NAVIGATION MENU]
 [1] 🚀 Run Master End-to-End Pipeline Audit (Data Profile + BPA + TMDL + PBIR + Reports)
 [2] 📊 Launch Microsoft Power BI Project (PMO_Model.pbip)
 [3] 🏗️  Create / Scaffold a Brand New Project (Interactive Project Wizard)
 [4] 📈 Generate Executive Project Brief & Stakeholder Reports
 [5] 🛡️  Run Best Practice Analyzer (BPA Gateway) & TMDL Direct Lake Sync
 [6] 🔍 Inspect Data Quality, Table Volumes & Foreign Key Integrity
 [7] 📑 View IFRS & Project Controls Governance Standards (IFRS 15, IAS 37/16/38)
 [8] 📁 List All Registered Projects in Multi-Project Hub
 [9] 📌 View Power BI Service Dashboard Pinning & Alerting Guide
 [0] 🚪 Exit Control Center
```

---

## 🏗️ Multi-Project Architecture & Reusable Templates

The workspace is organized into a modular, multi-project framework enabling instant scaffolding of new engineering, maritime, defense, or construction projects:

```
AI Agentic PMO/
├── start.bat                             --> 1-Click Interactive Windows Launcher
├── pmo_wizard.py                         --> Interactive PMO Control Center & Project Scaffolder
├── PMO_Model.pbip                        --> Active Power BI Project (Enhanced PBIR)
├── PMO_Model.SemanticModel/              --> Synced Fabric Direct Lake Semantic Model
├── PMO_Model.Report/                     --> 16-Page PBIR Stakeholder Report Suite
│
├── templates/                            --> Reusable Master Templates
│   ├── csv_templates/                    --> Standard CSV Data Contracts (WBS, Date, EVM, VOR, Risk)
│   ├── project_charter_template.md       --> 11-Section Project Charter Template
│   ├── project_brief_template.md         --> C-Level Executive Project Brief Template
│   └── project_config_template.json      --> Project Config & Governance Parameters
│
├── projects/                             --> Multi-Project Workspace Hub
│   ├── 01_skjold_class_corvette/         --> Reference Project (Skjold-Class MTB 766M NOK)
│   └── 02_new_project_template/          --> Ready-to-Use Scaffolded New Project
│
├── agentic/                              --> Governed Automation & Scripting Suite
│   ├── 00_master_audit_and_run_all.py    --> Master Pipeline Orchestrator (All 7 Steps)
│   ├── 00_project_charter.md             --> Active Project Charter Specification
│   ├── 00_project_brief.md               --> Active Executive Project Brief Report
│   ├── scaffold_new_project.py           --> Automated Project Scaffolding Engine
│   ├── validate_bpa.py                   --> Best Practice Analyzer Gateway
│   ├── 11_sync_pbip.py                   --> TMDL to PBIP Syncer
│   ├── 14_generate_stakeholder_reports.py--> PBIR 16-Page Visual Generator (134 Visuals)
│   ├── 15_export_stakeholder_charter_reports.py --> DuckDB Charter Report Exporter
│   ├── 16_generate_project_brief_report.py      --> DuckDB Brief Generator
│   ├── 17_powerbi_service_dashboard_guide.md    --> Pin-to-Dashboard & Alerting Guide
│   └── ifrs.md                           --> IFRS Financial Compliance Framework
```

### 2. How to Scaffold a Brand New Project
1. Launch `python pmo_wizard.py` and select **`[3] Create / Scaffold a Brand New Project`**.
2. Or run non-interactively via CLI:
```powershell
python agentic/scaffold_new_project.py
```
3. A complete project folder is created in `projects/<project_name>/` with customized `00_project_charter.md`, `00_project_brief.md`, `project_config.json`, and starter CSV data files ready for analysis!

---

## 📄 License & Confidentiality
Developed for **Frank Ellingsen** — Maritime Defense & Engineering Project Controls. All schemas, DAX definitions, and PBIR scripts are proprietary and optimized for Microsoft Fabric OneLake & Direct Lake deployment.

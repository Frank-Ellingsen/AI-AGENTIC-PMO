# AI Agentic PMO & Financial Controlling Portfolio Hub
**Author & Lead Controller:** Frank Ellingsen  
**Standards:** ANSI/EIA-748 Earned Value Management (EVM), IFRS 15, IAS 16, Rederiskatteordningen, KOSTRA, DuckDB, TMDL & Power BI Enhanced Projects (PBIP)  
**Interactive Entry Point:** Run [`start.bat`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/start.bat) or [`START_AI_PMO.py`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/START_AI_PMO.py)

---

## 1. Natural Workspace Subfolder Architecture

```
AI Agentic PMO/
├── START_AI_PMO.py                      <- Interactive Autonomous Prompt (auto-expects pasted job postings)
├── start.bat                            <- Windows Batch Launcher (1-click startup)
├── Start-AgenticPMO.ps1                 <- PowerShell Launcher
├── PORTFOLIO_HUB.md                     <- Portfolio Hub & Complete Domain Directory
├── raw_csv/                             <- Clean Domain-Specific Subfolders
│   ├── skagerak/                        <- Hydropower asset & settlement telemetry
│   ├── stadler/                         <- Rolling stock WLC & depot work orders
│   ├── sola_kommune/                    <- Municipal accounting & KOSTRA
│   ├── macgregor/                       <- AHC subsea cranes & EVM schedules
│   ├── izomax/                          <- AOGV live isolation & offshore dayrates
│   ├── mesta/                           <- Road maintenance Driftskontrakt Agder
│   ├── umoe/                            <- Naval defense composite shipyard (Skjold MLU)
│   ├── stavanger_faktura/               <- Municipal AP, EHF 3.0 & 3-way matching
│   ├── kongsberg/                       <- Marine energy & hybrid propulsion
│   ├── solvang/                         <- Gas shipping fleet (VLGC/LGC) & OPEX
│   └── kongsberg_discovery/             <- Ocean space robotics (HUGIN) & acoustics
├── agentic/                             <- Python Multi-Agent Systems & Pipelines
│   ├── pmo_folder_organizer.py          <- Automatic folder cleaner & catalog synchronizer
│   ├── pmo_portfolio_catalog.json       <- JSON registry of all 11 active domains
│   └── reports/                         <- Executive Briefs, Closing Reports & Audit Memos (25 reports)
└── *.pbip & *.Report & *.SemanticModel  <- 11 Production-Ready Power BI Projects
```

---

## 2. Master Domain Portfolio Directory (11 Verticals)

| # | Organization & Sector | Role | PBIP File | Intelligence Dossier | Executive Reports |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **01** | **Skagerak Kraft AS**<br>*(Energy Wholesale & Settlement)* | Rådgiver Back Office | [**`Skagerak_BackOffice.pbip`**](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/Skagerak_BackOffice.pbip) | [`skagerak_backoffice_dossier.md`](file:///C:/Users/frank/.gemini/antigravity-cli/brain/dfb031b4-9785-4f15-9e1a-ffb273ac9132/skagerak_backoffice_dossier.md) | [`Skagerak_CFO_Settlement_Brief.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/reports/Skagerak_CFO_Settlement_Brief.md) |
| **02** | **Stadler Service Norway AS**<br>*(Rolling Stock Maintenance)* | Operations Analyst | [**`Stadler_Operations.pbip`**](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/Stadler_Operations.pbip) | [`stadler_operations_analyst_dossier.md`](file:///C:/Users/frank/.gemini/antigravity-cli/brain/dfb031b4-9785-4f15-9e1a-ffb273ac9132/stadler_operations_analyst_dossier.md) | [`Stadler_Executive_Operations_Brief.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/reports/Stadler_Executive_Operations_Brief.md) |
| **03** | **Sola kommune**<br>*(Municipal Strategic Finance)* | Økonomirådgiver | [**`Sola_Kommune_Okonomi.pbip`**](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/Sola_Kommune_Okonomi.pbip) | [`sola_okonomiradgiver_dossier.md`](file:///C:/Users/frank/.gemini/antigravity-cli/brain/dfb031b4-9785-4f15-9e1a-ffb273ac9132/sola_okonomiradgiver_dossier.md) | [`Sola_Kommunedirektor_Okonomi_Brief.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/reports/Sola_Kommunedirektor_Okonomi_Brief.md) |
| **04** | **MacGregor (OSD)**<br>*(Offshore Marine Cranes & EVM)* | Project Planner | [**`MacGregor_Project_Analytics.pbip`**](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/MacGregor_Project_Analytics.pbip) | [`macgregor_project_planner_dossier.md`](file:///C:/Users/frank/.gemini/antigravity-cli/brain/dfb031b4-9785-4f15-9e1a-ffb273ac9132/macgregor_project_planner_dossier.md) | [`MacGregor_VP_Project_Execution_Brief.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/reports/MacGregor_VP_Project_Execution_Brief.md) |
| **05** | **IZOMAX AS**<br>*(AOGV Live Pipeline Isolation)* | Project Controller | [**`Izomax_Project_Control.pbip`**](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/Izomax_Project_Control.pbip) | [`izomax_project_controller_dossier.md`](file:///C:/Users/frank/.gemini/antigravity-cli/brain/dfb031b4-9785-4f15-9e1a-ffb273ac9132/izomax_project_controller_dossier.md) | [`Izomax_Finance_Director_Brief.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/reports/Izomax_Finance_Director_Brief.md) |
| **06** | **Mesta AS**<br>*(Driftskontrakt Agder Roads)* | Prosjektstøtte | [**`Mesta_Driftskontrakt_Agder.pbip`**](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/Mesta_Driftskontrakt_Agder.pbip) | [`mesta_prosjektstotte_dossier.md`](file:///C:/Users/frank/.gemini/antigravity-cli/brain/dfb031b4-9785-4f15-9e1a-ffb273ac9132/mesta_prosjektstotte_dossier.md) | [`Mesta_Prosjektleder_Mnd_Rapport.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/reports/Mesta_Prosjektleder_Mnd_Rapport.md) |
| **07** | **Umoe Mandal AS**<br>*(Defense & Composite Shipyard)* | Prosjekt Controller | [**`Umoe_Mandal_Project_Analytics.pbip`**](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/Umoe_Mandal_Project_Analytics.pbip) | [`umoe_mandal_project_controller_dossier.md`](file:///C:/Users/frank/.gemini/antigravity-cli/brain/dfb031b4-9785-4f15-9e1a-ffb273ac9132/umoe_mandal_project_controller_dossier.md) | [`Umoe_Mandal_CFO_Executive_Brief.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/reports/Umoe_Mandal_CFO_Executive_Brief.md) |
| **08** | **Stavanger kommune**<br>*(Municipal AP, EHF 3.0 & ERP)* | Rådgiver faktura | [**`Stavanger_Kommune_Faktura.pbip`**](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/Stavanger_Kommune_Faktura.pbip) | [`stavanger_radgiver_faktura_dossier.md`](file:///C:/Users/frank/.gemini/antigravity-cli/brain/dfb031b4-9785-4f15-9e1a-ffb273ac9132/stavanger_radgiver_faktura_dossier.md) | [`Stavanger_Seksjonsleder_Faktura_Rapport.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/reports/Stavanger_Seksjonsleder_Faktura_Rapport.md) |
| **09** | **Kongsberg Maritime**<br>*(Marine Energy & Automation)* | Project Controller | [**`Kongsberg_Maritime_Project_Analytics.pbip`**](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/Kongsberg_Maritime_Project_Analytics.pbip) | [`kongsberg_maritime_project_controller_dossier.md`](file:///C:/Users/frank/.gemini/antigravity-cli/brain/dfb031b4-9785-4f15-9e1a-ffb273ac9132/kongsberg_maritime_project_controller_dossier.md) | [`Kongsberg_Maritime_CFO_Executive_Brief.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/reports/Kongsberg_Maritime_CFO_Executive_Brief.md) |
| **10** | **Solvang ASA**<br>*(Gas Shipping Fleet & OPEX)* | Controller | [**`Solvang_Fleet_Analytics.pbip`**](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/Solvang_Fleet_Analytics.pbip) | [`solvang_controller_dossier.md`](file:///C:/Users/frank/.gemini/antigravity-cli/brain/dfb031b4-9785-4f15-9e1a-ffb273ac9132/solvang_controller_dossier.md) | [`Solvang_CFO_Fleet_Performance_Brief.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/reports/Solvang_CFO_Fleet_Performance_Brief.md) |
| **11** | **Kongsberg Discovery**<br>*(Ocean Robotics HUGIN & Sonar)* | Project Controller | [**`Kongsberg_Discovery_Project_Analytics.pbip`**](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/Kongsberg_Discovery_Project_Analytics.pbip) | [`kongsberg_discovery_project_controller_dossier.md`](file:///C:/Users/frank/.gemini/antigravity-cli/brain/dfb031b4-9785-4f15-9e1a-ffb273ac9132/kongsberg_discovery_project_controller_dossier.md) | [`Kongsberg_Discovery_VP_Finance_Executive_Brief.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/reports/Kongsberg_Discovery_VP_Finance_Executive_Brief.md) |

---

## 3. How to Ingest the Next Job Posting

Next time you log on:
1. Double-click [`start.bat`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/start.bat) or run `python START_AI_PMO.py` in your terminal.
2. Simply **paste your new job posting or project requirements text**.
3. Press **ENTER twice** (or submit).
4. The system will autonomously:
   - Extract role specifications, accounting standards, and operational KPIs.
   - Generate mock CSVs into a dedicated `raw_csv/<domain>/` subfolder.
   - Run the DuckDB analytical validation engine.
   - Generate the TMDL Semantic Model and 6-page PBIR visual suite.
   - Create and organize all markdown reports, dossiers, and `.pbip` files.
   - Prompt you to open the finished report directly in Power BI Desktop!

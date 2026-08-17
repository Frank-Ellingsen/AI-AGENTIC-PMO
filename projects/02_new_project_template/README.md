# 📁 Standard Maritime Engineering Project (`PRJ-SAMPLE-2026`)
### AI Agentic PMO & Project Controlling Workspace
**Lead Project Controller:** Frank Ellingsen  
**Baseline BAC:** 120,000,000.00 NOK | **Execution Horizon:** 2026-01-31 to 2026-12-31

---

## 🧭 Project Navigation
* **Project Charter:** [`00_project_charter.md`](00_project_charter.md)
* **Executive Project Brief:** [`00_project_brief.md`](00_project_brief.md)
* **Configuration:** [`project_config.json`](project_config.json)
* **Raw CSV Data Contracts:** `raw_csv/`
  * `Dim_WBS.csv`
  * `Dim_Date.csv`
  * `Fact_EVM_Periodic.csv`
  * `Fact_Change_Request_VOR.csv`
  * `Fact_Risk_Register.csv`

---

## 🚀 How to Run Analysis on this Project
To audit or load this project into the AI Agentic PMO core model:
1. Populate `raw_csv/` with your specific work breakdown, monthly actuals, and risk register.
2. Run the Master Audit or launch `pmo_wizard.py` from the root directory.

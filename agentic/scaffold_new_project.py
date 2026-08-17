"""
Automated Project Scaffolding Engine
Project: AI Agentic PMO & Project Controlling Framework
Author: Frank Ellingsen (Lead Project Controller)

Scaffolds new engineering, maritime, defense, or construction PMO projects
with structured CSV contracts, Project Charter, Project Brief, and configuration.
"""

import sys
import json
import shutil
from pathlib import Path
from datetime import datetime

def scaffold_project(
    project_id: str,
    project_name: str,
    program_name: str = "Capital Project Delivery Program",
    currency: str = "NOK",
    lead_controller: str = "Frank Ellingsen",
    project_manager: str = "Project Manager",
    project_sponsor: str = "Executive Sponsor",
    contractor: str = "Contractor Yard / Entity",
    start_date: str = "2026-01-31",
    finish_date: str = "2026-12-31",
    status_date: str = "2026-06-30",
    baseline_bac: float = 100000000.0,
    target_dir_name: str = None
) -> Path:
    base_dir = Path(__file__).resolve().parent.parent
    templates_dir = base_dir / "templates"
    projects_dir = base_dir / "projects"
    projects_dir.mkdir(exist_ok=True)
    
    if not target_dir_name:
        safe_name = project_name.lower().replace(" ", "_").replace("-", "_")
        target_dir_name = f"prj_{safe_name}"
        
    target_project_dir = projects_dir / target_dir_name
    target_project_dir.mkdir(parents=True, exist_ok=True)
    
    # 1. Create subdirectories
    raw_csv_dir = target_project_dir / "raw_csv"
    reports_dir = target_project_dir / "reports"
    raw_csv_dir.mkdir(exist_ok=True)
    reports_dir.mkdir(exist_ok=True)
    
    # 2. Copy CSV templates
    csv_templates = templates_dir / "csv_templates"
    csv_files = [
        ("Dim_WBS_template.csv", "Dim_WBS.csv"),
        ("Dim_Date_template.csv", "Dim_Date.csv"),
        ("Fact_EVM_Periodic_template.csv", "Fact_EVM_Periodic.csv"),
        ("Fact_Change_Request_VOR_template.csv", "Fact_Change_Request_VOR.csv"),
        ("Fact_Risk_Register_template.csv", "Fact_Risk_Register.csv"),
    ]
    for src, dst in csv_files:
        src_path = csv_templates / src
        if src_path.exists():
            shutil.copy(src_path, raw_csv_dir / dst)
            
    # 3. Create Project Config JSON
    config_data = {
        "project_id": project_id,
        "project_name": project_name,
        "program_name": program_name,
        "currency": currency,
        "lead_controller": lead_controller,
        "project_manager": project_manager,
        "project_sponsor": project_sponsor,
        "contractor": contractor,
        "start_date": start_date,
        "finish_date": finish_date,
        "status_date": status_date,
        "baseline_bac": baseline_bac,
        "created_at": datetime.now().isoformat()
    }
    with open(target_project_dir / "project_config.json", "w", encoding="utf-8") as f:
        json.dump(config_data, f, indent=2)
        
    # 4. Generate Project Charter from Template
    charter_tmpl_path = templates_dir / "project_charter_template.md"
    if charter_tmpl_path.exists():
        with open(charter_tmpl_path, "r", encoding="utf-8") as f:
            charter_text = f.read()
            
        replacements = {
            "{{PROJECT_NAME}}": project_name,
            "{{PROJECT_ID}}": project_id,
            "{{LEAD_CONTROLLER}}": lead_controller,
            "{{PROJECT_MANAGER}}": project_manager,
            "{{PROJECT_SPONSOR}}": project_sponsor,
            "{{CONTRACTOR}}": contractor,
            "{{START_DATE}}": start_date,
            "{{FINISH_DATE}}": finish_date,
            "{{STATUS_DATE}}": status_date,
            "{{CURRENCY}}": currency,
            "{{BASELINE_BAC}}": f"{baseline_bac:,.2f}"
        }
        for k, v in replacements.items():
            charter_text = charter_text.replace(k, str(v))
            
        with open(target_project_dir / "00_project_charter.md", "w", encoding="utf-8") as f:
            f.write(charter_text)
            
    # 5. Generate Project Brief from Template
    brief_tmpl_path = templates_dir / "project_brief_template.md"
    if brief_tmpl_path.exists():
        with open(brief_tmpl_path, "r", encoding="utf-8") as f:
            brief_text = f.read()
            
        for k, v in replacements.items():
            brief_text = brief_text.replace(k, str(v))
            
        with open(target_project_dir / "00_project_brief.md", "w", encoding="utf-8") as f:
            f.write(brief_text)
            
    # 6. Generate Project README
    readme_text = f"""# 📁 {project_name} (`{project_id}`)
### AI Agentic PMO & Project Controlling Workspace
**Lead Project Controller:** {lead_controller}  
**Baseline BAC:** {baseline_bac:,.2f} {currency} | **Execution Horizon:** {start_date} to {finish_date}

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
"""
    with open(target_project_dir / "README.md", "w", encoding="utf-8") as f:
        f.write(readme_text)
        
    return target_project_dir

if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print("Scaffolding sample project...")
    p = scaffold_project(
        project_id="PRJ-SAMPLE-2026",
        project_name="Standard Maritime Engineering Project",
        program_name="Defense & Commercial Fleet Delivery",
        currency="NOK",
        lead_controller="Frank Ellingsen",
        project_manager="John Doe",
        project_sponsor="Naval Logistics Command",
        contractor="Umoe Mandal AS",
        start_date="2026-01-31",
        finish_date="2026-12-31",
        status_date="2026-06-30",
        baseline_bac=120000000.0,
        target_dir_name="02_new_project_template"
    )
    print(f"[OK] New project scaffolded at: {p}")

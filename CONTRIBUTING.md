# 🤝 Contributing to AI Agentic PMO

Thank you for your interest in contributing to the **AI Agentic PMO & Project Controlling Platform**! This project bridges advanced Earned Value Management (ANSI/EIA-748-D), IFRS accounting standards (IFRS 15, IAS 37/16/38), and Microsoft Fabric Direct Lake analytics.

---

## 🧭 Code of Architecture & Design Principles

All contributions must adhere to our four foundational pillars:

1. **Edward Tufte Data-Ink Maximization**:
   - Zero decorative drop shadows, gradient text, or icon-stuffed bento boxes.
   - Remove vertical gridlines from tables and charts.
   - Use direct data labeling on S-Curves and milestone timelines.
   - Left-align text columns, right-align numeric and currency values.
2. **Direct Lake Optimization**:
   - Zero calculated columns in Fact tables (`Fact_EVM_Periodic`, `Fact_Change_Request_VOR`, `Fact_Risk_Register`).
   - All analytical calculations must be implemented as governed DAX measures inside `_Measures.tmdl`.
3. **Best Practice Analyzer (BPA) Compliance**:
   - Every DAX measure must be assigned to one of the 8 standard display folders:
     `01 – EVM Core`, `02 – Variances & Indices`, `03 – Forecasting`, `04 – Risk`, `05 – VOR Governance`, `06 – RAG & Formatting`, `07 – Schedule Dates`, `08 – KPIs`.
   - Every DAX measure must include a descriptive docstring (`/// Description`).
4. **Referential Integrity**:
   - Zero orphan rows between Fact tables and Dimensions (`Dim_WBS`, `Dim_Date`).

---

## 🛠️ Development Workflow

### 1. Local Setup
Clone the repository and install the lightweight Python dependencies:
```bash
git clone https://github.com/your-org/ai-agentic-pmo.git
cd ai-agentic-pmo
pip install duckdb pandas
```

### 2. Making Changes to DAX Measures
1. Edit `semantic_model/tables/_Measures.tmdl`.
2. Sync the changes to the PBIP model:
   ```bash
   python agentic/11_sync_pbip.py
   ```
3. Run the automated Best Practice Analyzer (BPA) gateway:
   ```bash
   python agentic/validate_bpa.py
   ```

### 3. Making Changes to Power BI Visuals (PBIR)
1. Update `agentic/14_generate_stakeholder_reports.py`.
2. Regenerate the PBIR report containers:
   ```bash
   python agentic/14_generate_stakeholder_reports.py
   ```

### 4. Running the Full Test & Audit Suite
Before committing or opening a Pull Request, execute the master orchestrator to ensure 100% pass across all 7 pipeline stages:
```bash
python agentic/00_master_audit_and_run_all.py
```

---

## 📬 Pull Request Guidelines

1. Ensure all 7 stages in `00_master_audit_and_run_all.py` pass with 0 errors.
2. Maintain clear commit messages following Conventional Commits (e.g., `feat(dax): add TCPI variance measure`, `fix(pbir): align chart margins`).
3. For major new features or project templates, provide sample output reports in `projects/` or `agentic/reports/`.

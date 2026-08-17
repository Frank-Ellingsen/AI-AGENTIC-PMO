# 02 — Fabric Deployment Specification

## Workspace Architecture

- **Workspace Name:** `PMO_Analytics`
- **Lakehouse:** `lh_pmo`
- **Semantic Model:** `PMO_Model`

## Deployment Stages & Promotion Rules

1. **Dev Workspace:** Active development of PySpark notebooks, TMDL models, and report pages.
2. **Test Workspace:** Automated promotion via Azure DevOps pipeline upon PMO Lead approval.
3. **Prod Workspace:** Final production environment accessed by Executive Steering Committee, requiring explicit sign-off from Frank Ellingsen.

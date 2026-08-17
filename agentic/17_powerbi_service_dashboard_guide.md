# 📌 Power BI Service Dashboard Pinning & Alerting Guide
### Skjold-Class Stealth MTB Lifetime Extension & Upgrade Program (`PMO_Model.pbip`)
**Author:** Frank Ellingsen (Lead Project Controller)  
**Target Environment:** Power BI Service (app.powerbi.com) / Microsoft Fabric Workspace (`PMO-EVM-Capacity`)  
**Source Report:** [`PMO_Model.Report`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/PMO_Model.Report) — Page: `Section_09_Dashboard_Tiles`

---

## 🧭 1. Executive Overview

In Power BI Service, a **Dashboard** is a single-page canvas composed of pinned, interactive visual tiles aggregating the most critical operational, financial, and risk indicators across reports.

The `PMO_Model.pbip` reporting suite features a dedicated, tile-optimized page: **`Section_09_Dashboard_Tiles` ("9. Pin to Dashboard Hub & Alerts")**. Every visual on this page is formatted with high data-ink ratios, explicit metric titles, and standardized aspect ratios to allow one-click pinning into an **Executive MTB Steering Dashboard**.

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                     POWER BI SERVICE EXECUTIVE DASHBOARD LAYOUT (12-COLUMN GRID)                 │
├─────────────────┬─────────────────┬────────────────────────┬───────────────────┬─────────────────┤
│  Tile 1: CPI    │  Tile 2: SPI    │  Tile 3: EAC Forecast  │  Tile 4: VAC Diff │ Tile 5: Risk EMV│
│  (1x1 Card)     │  (1x1 Card)     │  (2x1 Card)            │  (2x1 Card)       │ (2x1 Card)      │
│  ALERT: < 0.95  │  ALERT: < 0.90  │  ALERT: > 805M NOK     │  ALERT: < -30M NOK│ ALERT: > 10M NOK│
├─────────────────┴─────────────────┴────────────────────────┼───────────────────┴─────────────────┤
│          Tile 6: Cumulative S-Curve Trend                  │      Tile 7: WBS L1 Spend vs EV     │
│          (6x4 Line Chart Visual Tile)                      │      (6x4 Column Chart Tile)        │
├────────────────────────────────────────────────────────────┼─────────────────────────────────────┤
│          Tile 8: Steering Committee Matrix                 │      Tile 9: Active Risk & Delays   │
│          (6x4 Summary Table Tile)                          │      (6x4 Risk Register Tile)       │
└────────────────────────────────────────────────────────────┴─────────────────────────────────────┘
```

---

## 🎯 2. Pinned Visual Tile Catalog (`Section_09_Dashboard_Tiles`)

| Tile Ref | Visual ID | Visual Type | Governed Measure / Query | Tile Size (Cols x Rows) | Purpose & Value in Service Dashboard |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **Tile 1** | `c_tile_cpi` | Single Card | `_Measures.CPI` | **1 x 1** | Real-time cost efficiency indicator (0.951). Alertable. |
| **Tile 2** | `c_tile_spi` | Single Card | `_Measures.SPI` | **1 x 1** | Real-time schedule velocity indicator (0.835). Alertable. |
| **Tile 3** | `c_tile_eac` | Single Card | `_Measures.EAC` | **2 x 1** | Projected final program cost (805.53M NOK). Alertable. |
| **Tile 4** | `c_tile_vac` | Single Card | `_Measures.VAC` | **2 x 1** | Projected budget variance at closeout (-39.53M NOK). Alertable. |
| **Tile 5** | `c_tile_risk_emv` | Single Card | `_Measures.Active_Risk_EMV` | **2 x 1** | Active probability-weighted risk exposure (12.40M NOK). |
| **Tile 6** | `c_tile_tcpi` | Single Card | `_Measures.TCPI_EAC` | **2 x 1** | Required cost efficiency index to finish within EAC (0.95). |
| **Tile 7** | `ch_tile_scurve`| Line Chart | `PV`, `EV`, `AC` by `Year_Month` | **6 x 4** | Time-series S-Curve trajectory with direct data labels. |
| **Tile 8** | `ch_tile_wbs_perf`| Column Chart | `EV`, `AC` by `WBS_L1` | **6 x 4** | Work breakdown execution comparison across 8 packages. |
| **Tile 9** | `tbl_tile_exec_matrix`| Table | `WBS_L1`, `CAM`, `BAC`, `EV`, `CPI`, `SPI`, `%` | **6 x 4** | High-level steering committee delivery scorecard. |
| **Tile 10**| `tbl_tile_risk_alerts`| Table | `Risk_ID`, `Category`, `EMV`, `Delay`, `Owner` | **6 x 4** | Active risk radar showing critical path delay days. |

---

## 🔔 3. Power BI Service Data-Driven Alerts Configuration

Power BI Service enables native **Data Alerts** on single-number card and gauge tiles pinned to a dashboard. When refreshed data breaches defined thresholds, Power BI sends automated email notifications and mobile push alerts.

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                             AUTOMATED DATA ALERT & GOVERNANCE FLOW                               │
├────────────────────────────────┬────────────────────────────────┬───────────────────────────────┤
│       1. METRIC THRESHOLD      │       2. NOTIFICATION TYPE     │       3. ACTION RECIPIENT     │
│  • CPI < 0.95                  │  • Push Alert + Email          │  • Lead Controller (Frank E.) │
│  • EAC > 805,000,000 NOK       │  • High-Priority Email         │  • Project Director & CFO     │
│  • Active Risk EMV > 12.0M NOK │  • Power Automate Teams Post   │  • Risk Manager & Legal       │
│  • Max Critical Delay > 30d    │  • Weekly Steering Summary     │  • Yard Production Manager    │
└────────────────────────────────┴────────────────────────────────┴───────────────────────────────┘
```

### 3.1 Step-by-Step Alert Setup in Power BI Service
1. Open the **"Skjold-Class Executive MTB Steering Dashboard"** in Power BI Service.
2. Hover over **Tile 1 (`CPI Card`)** and click the **`...` (More options)** ellipsis in the top-right corner.
3. Select **Manage alerts** $\rightarrow$ Click **+ Add alert rule**.
4. Configure the alert rule parameters:
   * **Alert title**: `CRITICAL: CPI Below Defense Performance Floor`
   * **Condition**: **Is below**
   * **Threshold**: `0.95`
   * **Frequency**: **At most once an hour** (or *At most once every 24 hours*)
   * **Send me email**: **Checked**
5. Repeat for **Tile 3 (`EAC Forecast`)**:
   * **Alert title**: `ALERT: EAC Exceeds Contingency Threshold (805M NOK)`
   * **Condition**: **Is above**
   * **Threshold**: `805000000`
6. Repeat for **Tile 5 (`Active Risk EMV`)**:
   * **Alert title**: `ALERT: Program Risk Exposure Exceeds 12.0M NOK`
   * **Condition**: **Is above**
   * **Threshold**: `12000000`

---

## ⚡ 4. Microsoft Power Automate & Teams Integration

Power BI Data Alerts can automatically trigger **Power Automate Cloud Flows** to integrate into enterprise defense collaboration tools:

1. **Trigger**: When a Power BI data-driven alert is triggered (`CRITICAL: CPI Below Defense Performance Floor`).
2. **Action 1 (Post Message in Teams)**:
   * **Target**: `Skjold-LEP-Steering-Committee` Microsoft Teams Channel.
   * **Message Card**:
     > ⚠️ **Project Controls Alert**: Program Cost Performance Index ($CPI$) has dropped to **0.951** as of June 30, 2026. Cumulative Cost Variance is **-33.00M NOK**. Lead Project Controller **Frank Ellingsen** has initiated Root Cause Analysis on WBS 4.0 Propulsion & WBS 2.0 Composite Hull.
3. **Action 2 (Create Planner Task)**:
   * Automatically generate an action task in Microsoft Planner assigned to the responsible Control Account Manager (CAM).

---

## 🚀 5. Publishing & Pinning Workflow

### Step 1: Open and Refresh PBIP in Power BI Desktop
1. Launch [`PMO_Model.pbip`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/PMO_Model.pbip).
2. Click **Home $\rightarrow$ Refresh** to load latest CSV partitions.

### Step 2: Publish to Fabric Workspace
1. Click **Home $\rightarrow$ Publish**.
2. Select target workspace: **`PMO-EVM-Capacity`** (or `Fabric_DevTest`).

### Step 3: Create Dashboard & Pin Visuals
1. In Power BI Service, open the published report **`PMO_Model`**.
2. Navigate to **`9. Pin to Dashboard Hub & Alerts`**.
3. Hover over each visual and click the **Pin visual (📌)** icon.
4. In the dialog, select **New dashboard** and enter name: **`Skjold-Class Executive MTB Steering Dashboard`**.
5. Pin the remaining 9 tiles to the existing dashboard.
6. Arrange tiles in the 12-column grid as shown in the layout diagram above.

---

## 📁 Related Project Artifacts
- **Report Visual Generator Script**: [`agentic/14_generate_stakeholder_reports.py`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/14_generate_stakeholder_reports.py)
- **Master Pipeline Orchestrator**: [`agentic/00_master_audit_and_run_all.py`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/00_master_audit_and_run_all.py)
- **Project Charter**: [`agentic/00_project_charter.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/00_project_charter.md)
- **Project Brief**: [`agentic/00_project_brief.md`](file:///C:/Users/frank/Desktop/AI%20Agentic%20PMO/agentic/00_project_brief.md)

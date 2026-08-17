---
name: IFRS-and-Project-Reporting-Best-Practices
description: Comprehensive guide and financial compliance framework for aligning maritime defense project controls with International Financial Reporting Standards (IFRS 15, IAS 37, IAS 16, IAS 38).
---

# 📑 Best Practices: IFRS Accounting & Project Controls Governance
### Skjold-Class Corvette Lifetime Extension & Upgrade Program (`PRJ-SKJOLD-LEP-2025`)
**Target Roles:** Financial Controller, Lead Project Controller (**Frank Ellingsen**), PMO, Finance Director  
**Accounting Status Date:** 2026-06-30 (Period `2026-06`, Month 18 of 24)  
**Applicable Standards:** **IFRS 15** (Revenue Recognition), **IAS 37** (Provisions & Contingent Liabilities), **IAS 16** (Property, Plant & Equipment), **IAS 38** (Intangible Assets)

---

## 🧭 1. Executive Summary & Core Principles of Alignment

Aligning operational project management data (Earned Value Management - EVM) with International Financial Reporting Standards (IFRS) is critical for enterprise transparency, statutory auditability, and accurate general ledger (GL) presentation.

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│                               IFRS & EVM INTEGRATION ARCHITECTURE                               │
├────────────────────────────────┬────────────────────────────────┬───────────────────────────────┤
│     OPERATIONAL DATA LAYER     │      CONTROLS & EVM BRIDGE     │      FINANCIAL STATEMENTS     │
│  • Work Breakdown (Dim_WBS)    │  • Planned Value (PV = 766M)   │  • IFRS 15: Recognized Revenue│
│  • Periodic Actuals (Fact_EVM) │  • Earned Value (EV = 639.3M)  │  • IAS 16: Capitalized CIP    │
│  • Change Orders (Fact_VOR)    │  • Actual Cost (AC = 672.3M)   │  • IAS 37: Onerous Provisions │
│  • Risk Exposure (Fact_Risk)   │  • Cost Variance (CV = -33.0M) │  • Contract Assets/Liabilities│
└────────────────────────────────┴────────────────────────────────┴───────────────────────────────┘
```

### 1.1 Core Principles
1. **Consistency**: Ensure definitions of project costs, scope baselines ($BAC$), and physical progress percentages match identically between the PMO Direct Lake model and the corporate ERP/General Ledger.
2. **Traceability & Audit Trail**: Maintain an unbroken chain of custody from timecards, subcontractor progress certificates, and material receipts to WBS work packages and statutory financial notes.
3. **Periodicity & Close Sync**: Align the monthly EVM accounting cut-off (e.g., last calendar day of the month) with the corporate financial closing schedule to eliminate cut-off timing mismatches.

---

## 📈 2. IFRS 15: Revenue from Contracts with Customers (5-Step Model)

IFRS 15 mandates a structured five-step framework for revenue recognition on long-term defense and construction contracts.

```
  Step 1: Identify Contract  ──▶  Step 2: Identify Performance Obligations  ──▶  Step 3: Determine Transaction Price
                                                                                              │
  Step 5: Recognize Revenue Over Time (Input Method)  ◀──  Step 4: Allocate Transaction Price ◀┘
```

### 2.1 Step 1: Identify the Contract
* **Contract Reference**: Fixed Target Cost Contract with Variation Order (VOR) Mechanism between **Umoe Mandal AS** (Contractor) and the **Royal Norwegian Navy / Forsvarsmateriell (FMA)** (Client).
* **Contract Baseline**: Baseline Budget at Completion ($BAC$) locked at **766,000,000 NOK** across 19 Work Packages.

### 2.2 Step 2: Identify Performance Obligations
Under IFRS 15.22–30, performance obligations must be evaluated for distinct goods/services:
* In defense refit programs, the 8 WBS Level-1 packages represent integrated system capabilities bundled into a single overarching performance obligation: **"Delivery of certified, modernized stealth MTB fleet with verified >45 kt sprint speed and NATO STANAG 4774 cyber compliance."**
* Performance obligations are satisfied **over time** as the client controls the vessel throughout shipyard refit execution (IFRS 15.35(b)).

### 2.3 Step 3: Determine Transaction Price & Variable Consideration
Contract modifications and claims are governed under IFRS 15.18–21 and IFRS 15.56–58 (Variable Consideration Constraint):

| VOR Status Category | Count | Claimed Amount (NOK) | Approved Amount (NOK) | IFRS 15 Accounting Treatment |
| :--- | :---: | :--- | :--- | :--- |
| **Approved Variation Orders** | 5 | 18,550,000 NOK | **17,650,000 NOK** | **Included in Transaction Price**: Formally agreed scope changes (VOR-2025-001–004, VOR-2026-001). |
| **Pending / Under Review** | 2 | 6,350,000 NOK | 0 NOK | **Constrained / Excluded**: High probability of reversal until client sign-off (VOR-2026-002, VOR-2026-003). |
| **Rejected Variations** | 1 | 4,800,000 NOK | 0 NOK | **Excluded**: Claim rejected (VOR-2025-005); costs absorbed as internal cost overrun. |
| **TOTALS** | **8** | **29,700,000 NOK** | **17,650,000 NOK** | **Total Adjusted Transaction Price: 783,650,000 NOK** |

### 2.4 Step 4: Allocate Transaction Price to Performance Obligations
The transaction price is allocated to the baseline WBS Level-1 structure in proportion to the stand-alone budget allocations (Total Adjusted Price = **783.65M NOK**).

### 2.5 Step 5: Recognize Revenue Over Time (Input Method / EVM Parity)
Under IFRS 15.B15–B19, revenue is recognized using the **Input Method** based on costs incurred relative to total expected costs, or via the **Percentage of Completion** method calibrated to physical progress:
$$\text{Percentage of Completion (PoC)} = \frac{EV_{\text{Cum}}}{BAC} = \frac{639,273,023\text{ NOK}}{766,000,000\text{ NOK}} = \mathbf{83.46\%}$$
$$\text{Cumulative Recognized Revenue} = \mathbf{639,273,023\text{ NOK}}$$
$$\text{Cumulative Incurred Actual Costs (AC)} = \mathbf{672,265,863\text{ NOK}}$$
$$\text{Gross Contract Deficit (WIP Loss to Date)} = EV - AC = \mathbf{-32,992,841\text{ NOK}}$$

> [!IMPORTANT]
> Because actual costs incurred ($672.27\text{M NOK}$) exceed recognized earned revenue ($639.27\text{M NOK}$), the project has generated an operational **Cost Variance loss of -33.00M NOK** ($CPI = 0.951$). This deficit must be recognized immediately in profit or loss in the current accounting period.

---

## 🛡️ 3. IAS 37: Provisions, Contingent Liabilities & Onerous Contracts

Under **IAS 37**, entities must recognize a provision when:
1. An entity has a present legal or constructive obligation as a result of a past event.
2. It is probable that an outflow of resources embodying economic benefits will be required to settle the obligation.
3. A reliable estimate can be made of the amount of the obligation.

### 3.1 Quantitative Risk Exposure Analysis (`Fact_Risk_Register.csv`)
* **Total Gross Risk Exposure**: **78,000,000 NOK** across 7 program risks.
* **Total Portfolio Expected Monetary Value ($EMV = P \times I$)**: **24,000,000 NOK**.

| Risk Status | Count | Gross Cost Impact (NOK) | Weighted EMV (NOK) | Critical Delay | IAS 37 Financial Accounting Assessment |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **Active Risks** | 2 | 29,000,000 NOK | **9,400,000 NOK** | 55 Days | **Probable Outflow**: RSK-003 (CMS latency) & RSK-005 (Waterjet cavitation). Requires immediate balance sheet accrual. |
| **Open Risks** | 2 | 11,000,000 NOK | **3,000,000 NOK** | 34 Days | **Contingent Provision**: RSK-006 (Cyber audit) & RSK-007 (Sea trials weather). Recognized in contingency envelope. |
| **Mitigated Risks**| 2 | 30,000,000 NOK | 9,600,000 NOK | 75 Days | **Controlled**: RSK-001 (NDT resin test) & RSK-002 (OEM engine expeditor). Residual exposure low. |
| **Closed Risks** | 1 | 8,000,000 NOK | 2,000,000 NOK | 15 Days | **De-recognized**: RSK-004 (Lift fan resonance damper closed). |
| **ACTIVE + OPEN**| **4** | **40,000,000 NOK** | **12,400,000 NOK** | **35 Days Max** | **Total Active Provision Exposure** |

### 3.2 Onerous Contract Evaluation (IAS 37.66–69)
An **onerous contract** is a contract in which the unavoidable costs of meeting the obligations exceed the economic benefits expected to be received:
* **Forecast Cost at Completion ($EAC$)**: **805,533,212 NOK**
* **Authorized Adjusted Contract Price ($BAC_{\text{adj}}$)**: **783,650,000 NOK**
* **Anticipated Net Contract Loss at Completion**:
  $$\text{Anticipated Contract Deficit} = BAC_{\text{adj}} - EAC = 783,650,000 - 805,533,212 = \mathbf{-21,883,212\text{ NOK}}$$

> [!WARNING]
> **IAS 37 Provision Requirement**: Management must recognize an immediate **Onerous Contract Provision of 21.88M NOK** (or provide formal disclosure if approved VOR claims 2026-002 and 2026-003 are anticipated to expand the contract ceiling before year-end).

---

## 🏗️ 4. IAS 16 & IAS 38: Cost Capitalization vs. Operating Expenses

Accounting rules require segregating costs that create long-term capitalized assets (**IAS 16 Property, Plant & Equipment** / **IAS 38 Intangible Assets**) from project operational overheads:

```
                                  WBS ACCOUNTING CLASSIFICATION
                                                │
         ┌──────────────────────────────────────┴──────────────────────────────────────┐
         ▼                                                                             ▼
   CAPITALIZABLE (IAS 16 / IAS 38)                                               PERIOD EXPENSES (OpEx)
   • Construction in Progress (CIP)                                              • PMO Administrative Controls
   • Structural Carbon Infusion (WBS 2.0)                                        • Quality Audits & Compliance Overhead
   • Propulsion Machinery & Waterjets (WBS 4.0)                                  • Warranty Remediation Labor
   • Combat Radar Mast & CMS Software (WBS 6.0)                                  • Rework Costs Exceeding Normal Margin
```

| WBS Level 1 Package | Budget ($BAC$) | EV Earned (NOK) | AC Incurred (NOK) | Accounting Classification | Balance Sheet / P&L Treatment |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **WBS 1.0 PM & Engineering** | 50,000,000 | 45,791,618 | 45,298,695 | **Split (OpEx / IAS 38)** | WP-101 (28M) expensed as PMO overhead; WP-102 (22M) capitalized as naval architectural engineering. |
| **WBS 2.0 Composite Hull** | 187,000,000 | 185,920,000 | 196,351,464 | **Capitalizable (IAS 16)** | Capitalized as Construction in Progress (CIP) Hull asset. |
| **WBS 3.0 SES Lift System** | 61,000,000 | 59,920,000 | 61,469,776 | **Capitalizable (IAS 16)** | Capitalized as CIP Lift & Plenum Machinery. |
| **WBS 4.0 Propulsion** | 194,000,000 | 176,684,991 | 188,446,504 | **Capitalizable (IAS 16)** | Capitalized as CIP Main Engines & Waterjet Units. |
| **WBS 5.0 Electrical & IAS** | 58,000,000 | 48,974,934 | 50,963,898 | **Capitalizable (IAS 16 / 38)**| Switchboards (IAS 16); IAS Software licenses (IAS 38). |
| **WBS 6.0 Combat Systems** | 142,000,000 | 83,747,688 | 90,476,975 | **Capitalizable (IAS 16 / 38)**| 3D Radar Mast (IAS 16); CMS Tactical Software (IAS 38). |
| **WBS 7.0 Outfitting & Aux** | 42,000,000 | 38,233,791 | 39,258,553 | **Capitalizable (IAS 16)** | Capitalized as CIP HVAC/CBRN & Deck Piping. |
| **WBS 8.0 Commissioning** | 32,000,000 | 0 | 0 | **Capitalizable (IAS 16)** | Direct testing costs capitalized upon successful sea trials. |
| **TOTALS** | **766,000,000** | **639,273,023** | **672,265,863** | — | **684.0M Capitalizable CIP / 82.0M OpEx & Engineering** |

---

## 📊 5. Summary IFRS Financial Position (Status Date: 2026-06-30)

The table below reconciles the operational project controls metrics with statutory IFRS financial statement line items:

| Financial Statement Metric | Reported Amount (NOK) | Reported Amount (M NOK) | Accounting Standard & Financial Basis |
| :--- | :--- | :--- | :--- |
| **Original Contract Target Price ($BAC$)** | **766,000,000 NOK** | **766.00M NOK** | Original locked baseline (Dim_WBS.csv). |
| **Approved Variable Consideration ($VOR$)**| **+17,650,000 NOK** | **+17.65M NOK** | IFRS 15.56 — 5 approved scope amendments. |
| **Authorized Contract Transaction Price** | **783,650,000 NOK** | **783.65M NOK** | Total authorized contractual billing ceiling. |
| **Cumulative Recognized Revenue** | **639,273,023 NOK** | **639.27M NOK** | IFRS 15 Input Method (83.46% PoC $\times$ 766M BAC). |
| **Cumulative Actual Costs Incurred ($AC$)** | **672,265,863 NOK** | **672.27M NOK** | Invoiced labor, materials, and subcontractor costs. |
| **Contract Work-in-Progress (WIP) Deficit** | **-32,992,841 NOK** | **-33.00M NOK** | Net cost overrun recognized in current period P&L. |
| **Approved Unbilled VOR Revenue** | **+17,650,000 NOK** | **+17.65M NOK** | Contract Asset (Unbilled revenue on approved changes). |
| **IAS 37 Active Risk EMV Exposure** | **12,400,000 NOK** | **12.40M NOK** | Probability-weighted active/open risk exposure. |
| **IAS 37 Anticipated Loss Provision ($EAC$)**| **21,883,212 NOK** | **21.88M NOK** | Onerous contract provision ($EAC - BAC_{\text{adj}}$). |
| **Estimate at Completion ($EAC$)** | **805,533,212 NOK** | **805.53M NOK** | Total projected cost at naval fleet handover. |

---

## 👥 6. Governance, Internal Controls & Audit Checklist

### 6.1 Monthly Controller-Finance Synchronization
1. **Monthly EVM-GL Parity Audit**: The Project Controller (Frank Ellingsen) and Finance Director execute a formal reconciliation of `Fact_EVM_Periodic` actuals against the SAP/ERP General Ledger on the 1st business day following month-end close.
2. **Variance Threshold Protocol**: Any work package with cost variance ($CV$) or schedule variance ($SV$) exceeding **$\pm 5.0\%$** or **$\pm 5.0\text{M NOK}$** requires a formal Root Cause Analysis (RCA) and remediation plan.
3. **VOR Revenue Lock**: No revenue is recognized on pending VORs (e.g., VOR-2026-002 and VOR-2026-003) until formal FMA contract amendment sign-off is received.

### 6.2 External Auditor Defense Checklist
- [x] **Contract Documentation**: Signed prime contract and 5 approved VOR amendments on file.
- [x] **Input Method Substantiation**: EVM percentage of completion verified against physical CAM milestone sign-offs.
- [x] **Cost Incurrence Evidence**: Timesheets, subcontractor invoices, and material receipts reconciled to Work Package Task IDs.
- [x] **Risk Register Valuation**: Quantitative probability and impact models documented for active risks RSK-003 through RSK-007.
- [x] **Onerous Contract Disclosure**: Management contingency reserve allocation and EAC forecast audited.

---

## ✍️ 7. Document Approval & Sign-Off

```
__________________________________                    __________________________________
Frank Ellingsen                                       Chief Financial Officer / Finance Lead
Lead Project Controller & Delivery Lead               Umoe Mandal AS
Umoe Mandal AS

Date: 2026-06-30                                      Date: 2026-06-30
```
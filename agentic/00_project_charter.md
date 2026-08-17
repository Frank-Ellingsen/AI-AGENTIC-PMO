# Project Charter — Skjold-Class Stealth Fast Patrol MTB Lifetime Extension & Upgrade Program
### Royal Norwegian Navy (Sjøforsvaret) / Forsvarsmateriell (FMA) / Umoe Mandal AS

---

## 🧭 1. Document Control & Project Identity

| Attribute | Project Specification |
| :--- | :--- |
| **Project Name** | **Skjold-Class Corvette / Stealth Fast Patrol MTB Lifetime Extension & Upgrade Program** |
| **Project Code / ID** | `PRJ-SKJOLD-LEP-2025` |
| **Project Manager & Controls Lead** | **Frank Ellingsen** (Lead Project Controller & Delivery Lead) |
| **Project Sponsor** | **Royal Norwegian Navy (Sjøforsvaret)** / **Norwegian Defence Materiel Agency (Forsvarsmateriell - FMA)** |
| **Prime Contractor & Shipyard** | **Umoe Mandal AS**, Mandal, Norway |
| **Contract Type** | Fixed Target Cost with Incentive Fee & Variation Order (VOR) Mechanism |
| **Contractual Start Date** | **2025-01-31** (Program Kickoff & Inception) |
| **Baseline Finish Date** | **2026-12-31** (Harbor/Sea Acceptance Handover) |
| **Active Accounting Status Date** | **2026-06-30** (Period `2026-06`, Month 18 of 24) |
| **Reporting Currency** | Norwegian Kroner (**NOK**) |

---

## 🎯 2. Strategic Business Case & Justification

### 2.1 Operational Context & Strategic Need
The Skjold-class corvettes (Surface Effect Ships - SES) constitute the vanguard of the Royal Norwegian Navy’s littoral defense and coastal anti-surface warfare (ASuW) capability. Operating in challenging Scandinavian archipelagos and Arctic waters, their high-speed sprint capacity (>45 knots), stealth carbon-sandwich composite construction, and low radar/infrared cross-section make them critical national defense assets.

With original components reaching obsolescence, the **Lifetime Extension Program (LEP)** provides comprehensive hull structural reinforcement, propulsion overhaul, combat sensor modernization, and cybersecurity hardening to ensure operational readiness through **2035+**.

### 2.2 Economic Return on Investment (ROI)
* **Cost Efficiency**: Total baseline budget allocation of **766.0M NOK** provides modern combat capability equivalent to ~80% of a newly procured surface combatant.
* **Capital Preservation**: Constructing replacement vessels of comparable stealth and speed specifications is estimated at **3.5B+ NOK per hull**, representing >75% direct capital cost avoidance.
* **Rapid Deployment**: The 24-month refit lifecycle delivers operational assets back to the fleet significantly faster than a 6-to-8 year new-build procurement cycle.

---

## 🏆 3. Program Goals & Success Criteria

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   STRATEGIC SUCCESS PILLARS                                      │
├──────────────────────────┬──────────────────────────┬──────────────────────────┬─────────────────┤
│    1. SPEED & MOBILITY   │    2. COMBAT DOMINANCE   │   3. CYBER & COMPLIANCE  │   4. CONTROLS   │
│  • Verified >45 kt sprint│  • 3D AESA Radar Mast    │  • NATO STANAG 4774 live │ • EAC <= 805.5M │
│  • SES Lift skirt sealed │  • Kongsberg CMS Link 16 │  • NSM Cyber Audit passed│ • Handover Q4 26│
│  • Cavitation suppressed │  • NSM Launcher armed    │  • HAT/SAT zero blockers │ • SPI/CPI target│
└──────────────────────────┴──────────────────────────┴──────────────────────────┴─────────────────┘
```

1. **Vessel Performance & Speed**: Achieve certified sea trials speed exceeding **45 knots** in sea states up to Douglas Scale 3, with zero harmful cavitation on Kamewa waterjet impellers.
2. **Combat Systems Integration**: Full operational integration of the new 3D AESA air/surface surveillance radar mast, Kongsberg Tactical Combat Management System (CMS), dual-stack Link 16 / Link 22 datalinks, and 8-cell Naval Strike Missile (NSM) deck launchers.
3. **Cybersecurity & NATO Compliance**: 100% compliance with NATO STANAG 4774 security standards and Norwegian National Security Authority (NSM) cybersecurity certification for the Integrated Automation System (IAS).
4. **Schedule & Financial Governance**: Deliver all work packages on or before **December 31, 2026**, within the authorized contingency cost ceiling of **805.5M NOK EAC**.

---

## 💰 4. Baseline Budget, Cost Estimates & Earned Value Financials

Financials are reconciled via the **DuckDB PMO Analytical Engine** at active accounting status date **2026-06-30**:

| Cost & EVM Metric | Value (NOK) | Value (M NOK) | % of BAC | Status / Assessment |
| :--- | :--- | :--- | :--- | :--- |
| **Total Baseline Cost ($BAC$)** | **766,000,000 NOK** | **766.00M NOK** | 100.0% | Original contractual scope across 19 Work Packages. |
| **Approved Variation Orders ($VOR$)** | **+17,650,000 NOK** | **+17.65M NOK** | +2.3% | 5 approved contract amendments (VOR-2025-001–004, VOR-2026-001). |
| **Adjusted Baseline ($BAC_{\text{adj}}$)** | **783,650,000 NOK** | **783.65M NOK** | 102.3% | Authorized contractual spending limit. |
| **Planned Value Cumulative ($PV$)** | **766,000,000 NOK** | **766.00M NOK** | 100.0% | Full schedule baseline expired at Month 18. |
| **Earned Value Cumulative ($EV$)** | **639,273,023 NOK** | **639.27M NOK** | 83.5% | Physical progress earned across all WBS tasks. |
| **Actual Cost Cumulative ($AC$)** | **672,265,863 NOK** | **672.27M NOK** | 87.8% | Total booked expenditures and subcontractor invoices. |
| **Cost Variance ($CV = EV - AC$)** | **-32,992,841 NOK** | **-33.00M NOK** | -4.3% | **Cost Overrun** (driven by carbon layup rework & ducting upgrades). |
| **Schedule Variance ($SV = EV - PV$)**| **-126,726,977 NOK**| **-126.73M NOK**| -16.5% | **Schedule Lag** (driven by OEM gas turbine delivery delays). |
| **Cost Performance Index ($CPI$)** | **0.951** | — | — | Unfavorable ($< 1.00$); spending 1.05 NOK for every 1.00 NOK earned. |
| **Schedule Performance Index ($SPI$)**| **0.835** | — | — | Delayed ($< 1.00$); progressing at 83.5% of planned schedule rate. |
| **Estimate to Complete ($ETC$)** | **133,267,349 NOK** | **133.27M NOK** | 17.4% | Projected remaining cost to complete based on $(BAC - EV)/CPI$. |
| **Estimate at Completion ($EAC$)** | **805,533,212 NOK** | **805.53M NOK** | 105.2% | Final expected program cost at project closeout. |
| **Variance at Completion ($VAC$)** | **-39,533,212 NOK** | **-39.53M NOK** | -5.2% | Projected overrun at completion against 766M NOK baseline. |
| **To-Complete Performance ($TCPI_{\text{BAC}}$)**| **1.35** | — | — | Required cost efficiency to recover original BAC (High risk). |
| **To-Complete Performance ($TCPI_{\text{EAC}}$)**| **0.95** | — | — | Realistic cost efficiency required to finish within EAC forecast. |

---

## 📦 5. Program Scope & Work Breakdown Structure (WBS)

The project scope encompasses **8 Work Breakdown Structure (WBS) Level 1 packages** and **19 Work Packages (WPs)**:

```
                                  SKJOLD-CLASS MTB LIFETIME EXTENSION WBS
                                                     │
       ┌───────────┬───────────┬───────────┬─────────┴─────────┬───────────┬───────────┬───────────┐
       │           │           │           │                   │           │           │           │
     WBS 1.0     WBS 2.0     WBS 3.0     WBS 4.0             WBS 5.0     WBS 6.0     WBS 7.0     WBS 8.0
     PM & Eng    Composite   SES Lift   Propulsion          Electrical   Combat &    Auxiliary   Trials &
    (50.0M NOK) (187.0M NOK)(61.0M NOK)(194.0M NOK)        (58.0M NOK)  Sensors     (42.0M NOK) Commission
                                                                        (142.0M NOK)             (32.0M NOK)
```

| Task ID | WBS | WBS Level 1 Package | Work Package Scope Description | CAM | Baseline Budget ($TBC$) | Physical Progress |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **WP-101** | 1.1 | Project Management & Engineering | PMO - Project Controlling, EVM Auditing & QA | Frank Ellingsen | 28,000,000 NOK | 85.0% |
| **WP-102** | 1.2 | Project Management & Engineering | Basic & Detailed Hull Structural Engineering | Torill Aas | 22,000,000 NOK | 100.0% |
| **WP-201** | 2.1 | Composite Hull & Structure | FRP Carbon Sandwich Hull Vacuum Infusion | Henrik Dale | 85,000,000 NOK | 100.0% |
| **WP-202** | 2.2 | Composite Hull & Structure | Bulkheads - Wet Decks & Machinery Foundations | Henrik Dale | 48,000,000 NOK | 98.5% |
| **WP-203** | 2.3 | Composite Hull & Structure | Stealth Superstructure & Radar Mast Fabrication | Henrik Dale | 54,000,000 NOK | 97.2% |
| **WP-301** | 3.1 | Air Cushion & SES Lift System | Centrifugal Lift Fans & Drive System Installation | Eirik Berg | 36,000,000 NOK | 98.0% |
| **WP-302** | 3.2 | Air Cushion & SES Lift System | Bow Finger Skirt & Stern Bag Skirt Assembly | Eirik Berg | 25,000,000 NOK | 98.5% |
| **WP-401** | 4.1 | Propulsion & Machinery | Main Gas Turbines & Titanium Exhaust Silencers | Astrid Solberg | 92,000,000 NOK | 90.5% |
| **WP-402** | 4.2 | Propulsion & Machinery | Auxiliary Diesel Engines & Reduction Gearboxes | Astrid Solberg | 44,000,000 NOK | 93.0% |
| **WP-403** | 4.3 | Propulsion & Machinery | Waterjet Propulsion Units & Steering Hydraulics | Astrid Solberg | 58,000,000 NOK | 90.2% |
| **WP-501** | 5.1 | Electrical & Automation | Main Switchboards - Transformers & Cable Routing| Martin Lie | 32,000,000 NOK | 88.0% |
| **WP-502** | 5.2 | Electrical & Automation | Integrated Automation System (IAS) & Cyber | Martin Lie | 26,000,000 NOK | 80.0% |
| **WP-601** | 6.1 | Combat & Sensor Systems | 3D Air/Surface Radar & Optronics Sensor Mast | Silje Moen | 42,000,000 NOK | 65.0% |
| **WP-602** | 6.2 | Combat & Sensor Systems | Tactical Combat Management System (CMS) | Silje Moen | 62,000,000 NOK | 55.0% |
| **WP-603** | 6.3 | Combat & Sensor Systems | Naval Strike Missile (NSM) Deck Launchers | Silje Moen | 38,000,000 NOK | 58.0% |
| **WP-701** | 7.1 | Outfitting & Auxiliary Systems | HVAC - Chilled Water & CBRN Overpressure System | Tore Hansen | 18,000,000 NOK | 92.0% |
| **WP-702** | 7.2 | Outfitting & Auxiliary Systems | Firefighting - Bilge - Fuel & Deck Machinery | Tore Hansen | 24,000,000 NOK | 90.0% |
| **WP-801** | 8.1 | Trials & Commissioning | Harbor Acceptance Trials (HAT) & Dock Tests | Tore Hansen | 14,000,000 NOK | 0.0% (Planned Q3 26) |
| **WP-802** | 8.2 | Trials & Commissioning | Sea Acceptance Trials (SAT) & Speed Verification | Tore Hansen | 18,000,000 NOK | 0.0% (Planned Q4 26) |
| **TOTAL** | — | **All 8 WBS L1 Packages** | **19 Work Packages Across Program Lifecycle** | — | **766,000,000 NOK** | **83.5% (Overall EV)**|

---

## ⚠️ 6. Program Risks, Issues & Exposure Governance

### 6.1 Quantitative Risk Exposure
* **Total Active Risks**: 4 active risks totaling **12,400,000 NOK EMV** ($\text{Expected Monetary Value} = P \times I$).
* **Max Active Schedule Exposure**: **35 Days** critical path delay.

| Risk ID | Task ID | Risk Category | Risk Description | Prob ($P$) | Cost Impact ($I$) | EMV ($P \times I$) | Delay (Days) | Status | Mitigation Action Plan | Owner CAM |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RSK-001** | WP-201 | Technical | Resin dry-spots or void defects during large-scale carbon infusion | 0.20 | 12.0M NOK | 2.40M NOK | 30 | **Mitigated** | Ultrasonic NDT matrix and pre-infusion coupon testing. | Henrik Dale |
| **RSK-002** | WP-401 | Subcontractor | Main gas turbine delivery lag from OEM supply chain backlog | 0.40 | 18.0M NOK | 7.20M NOK | 45 | **Mitigated** | Dedicated on-site expediting engineer at OEM facility. | Astrid Solberg |
| **RSK-003** | WP-602 | Software & Integration | CMS sensor bus interface latency exceeding 50ms requirement | 0.35 | 14.0M NOK | **4.90M NOK** | 35 | **Active** | Joint engineering taskforce with Kongsberg; Hardware-in-the-loop simulation. | Silje Moen |
| **RSK-004** | WP-301 | Technical | Lift fan dynamic vibration resonance at high cushion pressure | 0.25 | 8.0M NOK | 2.00M NOK | 15 | **Closed** | Optimized elastomeric shock mounts & reinforced air plenum stiffeners. | Eirik Berg |
| **RSK-005** | WP-403 | Technical | Waterjet cavitation and thrust loss at sprint speeds >45 knots | 0.30 | 15.0M NOK | **4.50M NOK** | 20 | **Active** | SINTEF Ocean cavitation tunnel tests; intake lip geometry optimization. | Astrid Solberg |
| **RSK-006** | WP-502 | Compliance | NSM cybersecurity accreditation audit timeline bottlenecks | 0.25 | 6.0M NOK | **1.50M NOK** | 20 | **Open** | Certified military cyber consultant conducting pre-audit gap remediation. | Martin Lie |
| **RSK-007** | WP-802 | Operational | Adverse autumn sea states in Skagerrak delaying official SAT trials | 0.30 | 5.0M NOK | **1.50M NOK** | 14 | **Open** | Reserved secondary sheltered testing corridor in Mannefjorden/Ryfylke fjords. | Tore Hansen |

### 6.2 Program Issues Summary
1. **Cumulative Cost Overrun (-33.0M NOK)**: Driven by initial FRP sandwich infusion parameter tuning and titanium silencer material price escalations.
2. **Schedule Slippage (-126.7M NOK / 45 days)**: Driven by OEM gas turbine delivery delays, currently being compressed during electrical and piping pre-outfitting stages.

---

## 🔗 7. Program Dependencies & Critical Path Network

```mermaid
graph TD
    classDef wbs fill:#E3F2FD,stroke:#1E88E5,stroke-width:1.5px,color:#0D47A1;
    classDef gate fill:#FFF3E0,stroke:#F57C00,stroke-width:2px,color:#E65100;
    classDef test fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#1B5E20;

    WBS201["WBS 2.1: Carbon Hull Infusion & Curing"]:::wbs --> WBS202["WBS 2.2: Bulkheads & Machinery Beds"]:::wbs
    WBS202 --> WBS203["WBS 2.3: Stealth Superstructure"]:::wbs
    
    OEM_GT["OEM Gas Turbine Delivery (RSK-002)"]:::gate --> WBS401["WBS 4.1: Gas Turbine Lowering & Shaft Align"]:::wbs
    WBS202 --> WBS401
    WBS401 --> WBS403["WBS 4.3: Waterjet Propulsion Coupling"]:::wbs
    SINTEF["SINTEF Cavitation Tunnel Test (RSK-005)"]:::gate --> WBS403

    WBS203 --> WBS601["WBS 6.1: 3D Radar Mast Fabrication & Mount"]:::wbs
    KDA["Kongsberg CMS Software Release (RSK-003)"]:::gate --> WBS602["WBS 6.2: CMS Tactical Bus Integration"]:::wbs
    WBS601 --> WBS602
    WBS602 --> WBS603["WBS 6.3: NSM Missile Launchers"]:::wbs

    WBS401 --> WBS501["WBS 5.1: Electrical Switchboards & Cable Pull"]:::wbs
    WBS501 --> WBS502["WBS 5.2: IAS Automation & Network Switch"]:::wbs
    NSM_CYBER["NSM Cyber Accreditation (RSK-006)"]:::gate --> WBS502

    WBS301["WBS 3.1: SES Lift Fan Assembly"]:::wbs --> WBS801["WBS 8.1: Harbor Acceptance Trials (HAT)"]:::test
    WBS302["WBS 3.2: Rubber Skirt Installation"]:::wbs --> WBS801
    WBS403 --> WBS801
    WBS502 --> WBS801
    WBS603 --> WBS801
    WBS701["WBS 7.1: CBRN & HVAC"]:::wbs --> WBS801
    WBS702["WBS 7.2: Deck Piping"]:::wbs --> WBS801

    WBS801 --> HAT_SIGN["HAT Milestone Signoff"]:::gate
    HAT_SIGN --> WBS802["WBS 8.2: Sea Acceptance Trials (SAT >45kt)"]:::test
    WBS802 --> RNoN_HANDOVER["Final RNoN Fleet Handover (2026-12-31)"]:::gate
```

### 7.1 Key Critical Path Precedence
1. **Hull to Machinery Window**: WBS 2.1/2.2 structural resin curing must achieve barcol hardness certification prior to machinery bed loading and gas turbine lowering.
2. **Propulsion to Waterjet Alignment**: Gas turbine bed alignment strictly precedes Kamewa waterjet steering hydraulic coupling.
3. **Combat Management & Sensors**: 3D Radar mast physical erection and Kongsberg software interface bus release are hard prerequisites for CMS integration testing.
4. **Automation to Acceptance**: NATO STANAG 4774 network security accreditation is mandatory before conducting live harbor engine dock tests.
5. **HAT to SAT Gate**: 100% resolution of Category-1 HAT punch list deviations is required prior to embarking on high-speed Skagerrak Sea Acceptance Trials.

---

## 📅 8. Contractual Milestone Schedule Baseline

The program is governed by **11 Gateway Milestones** mapped across the 24-month delivery horizon (Kickoff to Navy Handover):

```
  2025-01       2025-04       2025-07       2025-10       2026-01       2026-03       2026-06       2026-08       2026-10       2026-11       2026-12
    M01           M02           M03           M04           M05           M06           M07           M08           M09           M10           M11
     │             │             │             │             │             │             │             │             │             │             │
     ▼             ▼             ▼             ▼             ▼             ▼             ▼             ▼             ▼             ▼             ▼
  Kickoff       Naval Eng     Carbon Hull     SES Lift     Gas Turbines   3D Radar      STATUS DATE   CMS & Cyber     HAT Dock      SAT Speed    Final Fleet
  Baseline       Freeze        Infusion        Skirts        Lowered        Mast       (Month 18/24)  Accredited     Machinery     (>45 kt)      Handover
  [DONE]        [DONE]        [DONE]        [DONE]        [DONE]        [DONE]        [ACTIVE]      [UPCOMING]    [UPCOMING]    [UPCOMING]    [UPCOMING]
```

| Milestone ID | Key Program Milestone Deliverable | Baseline Date | Actual / Forecast | Variance (Days) | Critical Path | Status / Verification Criteria |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **M01** | **Program Kickoff & Contract Baseline Sign-off** | **2025-01-31** | 2025-01-31 | 0d | Yes | **Completed** — PMB baseline ($BAC = 766.0M NOK$) locked. |
| **M02** | **Naval Architecture Structural Freeze** | **2025-04-30** | 2025-04-30 | 0d | Yes | **Completed** — Hull laminate calculations & finite element analysis sign-off. |
| **M03** | **FRP Carbon Sandwich Hull Vacuum Infusion** | **2025-07-31** | 2025-07-31 | 0d | Yes | **Completed** — Ultrasonic NDT void-free certification achieved on forward keel. |
| **M04** | **SES Lift Fans & Rubber Skirt Assembly** | **2025-10-31** | 2025-10-31 | 0d | No | **Completed** — Cushion air plenum pressure seals verified under load. |
| **M05** | **Main Gas Turbines & Titanium Silencer Lowering** | **2026-01-31** | 2026-01-31 | 0d | Yes | **Completed** — Pratt & Whitney engines seated on vibration dampers. |
| **M06** | **3D AESA Radar Mast Erection & Hardware Mount** | **2026-03-31** | 2026-03-31 | 0d | Yes | **Completed** — Carbon composite mast erected; optronic sensor array aligned. |
| **M07** | **Active Accounting Status Date Demarcation** | **2026-06-30** | 2026-06-30 | 0d | Yes | **Active / Current** — EV: 639.3M, AC: 672.3M, CV: -33.0M, SV: -126.7M NOK. |
| **M08** | **Kongsberg CMS Interface & IAS Cyber Accreditation**| **2026-08-31** | 2026-09-15 | +15d | Yes | **Upcoming** — NSM STANAG 4774 cyber clearance & CMS latency test (<50ms). |
| **M09** | **Harbor Acceptance Trials (HAT) & Dock Tests** | **2026-10-31** | 2026-11-05 | +5d | Yes | **Upcoming** — Moored dock tests, auxiliary diesel gen, chilled water HVAC runs. |
| **M10** | **Sea Acceptance Trials (SAT) & Speed Verification** | **2026-11-30** | 2026-12-05 | +5d | Yes | **Upcoming** — Skagerrak sprint test (>45 knots) & NSM launcher vibration test. |
| **M11** | **Final Commissioning & RNoN Fleet Handover** | **2026-12-31** | 2026-12-31 | 0d | Yes | **Upcoming** — Formal vessel acceptance by Forsvarsmateriell & Naval Staff. |

---

## 👥 9. Project Team Members, Roles & Governance Matrix (RACI)

```
                                  GOVERNANCE & LEADERSHIP STRUCTURE
                                                  │
                       ┌──────────────────────────┴──────────────────────────┐
                       │       Project Steering Committee (PSC)              │
                       │  • Commodore / Project Sponsor (FMA / RNoN)         │
                       │  • Managing Director (Umoe Mandal AS)               │
                       └──────────────────────────┬──────────────────────────┘
                                                  │
                                                  ▼
                       ┌─────────────────────────────────────────────────────┐
                       │     Project Manager & Lead Project Controller       │
                       │     Frank Ellingsen (PMO, EVM & Delivery Lead)      │
                       └──────────────────────────┬──────────────────────────┘
                                                  │
       ┌──────────────┬──────────────┬────────────┼────────────┬──────────────┬──────────────┐
       │              │              │            │            │              │              │
    Torill Aas    Henrik Dale    Eirik Berg  Astrid Solberg Martin Lie    Silje Moen    Tore Hansen
    Naval Arch     Composite      SES Lift    Propulsion    Electrical    Combat/CMS    Outfitting &
    CAM (1.2)      CAM (2.1-3)   CAM (3.1-2)  CAM (4.1-3)   & IAS (5.1-2) CAM (6.1-3)   Trials (7/8)
```

| Team Member | Project Role | Organization | Primary Work Package Ownership | Baseline BAC | RACI Assignment |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **Frank Ellingsen** | **Project Manager & Lead Project Controller** | Umoe Mandal AS | **WP-101** (PMO, EVM Controls, Financial QA) | 28,000,000 NOK | **Accountable (A)** |
| **Torill Aas** | Lead Naval Architect & Structural Lead | Umoe Mandal AS | **WP-102** (Basic & Detailed Hull Engineering) | 22,000,000 NOK | **Responsible (R)** |
| **Henrik Dale** | Composite & Structures CAM | Umoe Mandal AS | **WP-201, 202, 203** (Carbon Sandwich Hull & Superstructure) | 187,000,000 NOK | **Responsible (R)** |
| **Eirik Berg** | Mechanical & SES Lift Systems CAM | Umoe Mandal AS | **WP-301, 302** (Centrifugal Lift Fans & Skirts) | 61,000,000 NOK | **Responsible (R)** |
| **Astrid Solberg** | Propulsion & Machinery CAM | Umoe Mandal AS | **WP-401, 402, 403** (Gas Turbines, Diesels & Waterjets) | 194,000,000 NOK | **Responsible (R)** |
| **Martin Lie** | Electrical, Automation & IAS Cyber CAM | Umoe Mandal AS | **WP-501, 502** (Switchboards, IAS & NATO Cyber) | 58,000,000 NOK | **Responsible (R)** |
| **Silje Moen** | Combat Management & Sensors CAM | Umoe Mandal AS | **WP-601, 602, 603** (3D Radar, Kongsberg CMS & NSM) | 142,000,000 NOK | **Responsible (R)** |
| **Tore Hansen** | Outfitting, Trials & Commissioning CAM | Umoe Mandal AS | **WP-701, 702, 801, 802** (Auxiliary, CBRN, HAT & SAT) | 74,000,000 NOK | **Responsible (R)** |
| **Commodore / FMA Lead**| **Executive Project Sponsor Representative** | Forsvarsmateriell / RNoN | Program Steering Committee Governance | Client Principal | **Informed / Consulted** |

* **RACI Definition**: **R** = Responsible for execution; **A** = Accountable for final signoff/EVM compliance; **C** = Consulted for technical verification; **I** = Informed of milestone progress and commercial variations.

---

## 📱 10. Stakeholder Reporting Suite Mapping

The Project Charter is embedded as the foundation across the entire **15-page Power BI PBIP Reporting Suite**:

| Page ID | Display Name | Target Stakeholder Group | Primary Charter & EVM Information Focus |
| :--- | :--- | :--- | :--- |
| **`Section_00`** | **0. Project Charter & Governance** | **All Stakeholders / Steering Committee** | **Project Name, PM, Sponsor, Dates, BAC/EAC, Business Case, Goals, Milestone Schedule, Scope Table, Team CAMs, Risks, Dependencies.** |
| **`Section_01`** | 1. Project Director / Executive | C-Suite, Program Director, Navy Board | Charter Header Strip, S-Curve, CPI/SPI Badges, VAC, Contract Exposure, Executive Summary Table. |
| **`Section_02`** | 2. PMO & Project Controls | Project Controls Lead, EVM Analysts | Charter Header Strip, S-Curve, Periodic & Cumulative CV/SV Trends, TCPI BAC vs EAC, WBS Detail. |
| **`Section_03`** | 3. Project Manager & Delivery | Project Manager, Package Managers | Charter Header Strip, Delivery S-Curve, Milestone Schedule Slippage, Gantt Timing Matrix. |
| **`Section_04`** | 4. Site & Construction Execution | Yard Director, Production Managers | Charter Header Strip, Monthly Spend Velocity, Physical % vs AC, WBS L1 Execution Progress. |
| **`Section_05`** | 5. Cost Controller & Forecasting | Lead Cost Controller, Finance Controller| Charter Header Strip, Cost Waterfall ($BAC \rightarrow AC \rightarrow EAC$), VOR Claims Approval Log. |
| **`Section_06`** | 6. Subcontractors & CAMs | Control Account Managers, Partners | Charter Header Strip, CAM Performance Index Matrix, Subcontractor Earned Value vs Actuals. |
| **`Section_07`** | 7. Risk & Exposure Governance | Risk Manager, Commercial Counsel | Charter Header Strip, $5 \times 5$ Risk Probability/Impact Scatter Matrix, Active EMV, Schedule Impact. |
| **`Section_08`** | 8. Client & Owner Governance | FMA Representatives, Navy Inspectors | Charter Header Strip, Baseline vs Adjusted BAC, Client Milestone Status, VOR Commercial Log. |
| **`Drill_CAM`** | CAM Deep-Dive Drillthrough | Control Account Managers | Filtered CAM Task-level EVM breakdown with S-Curve and periodic variance bars. |
| **`Drill_WBS`** | WBS Deep-Dive Drillthrough | Systems Engineers & Package Leads | Granular Work Package deep-dive with time-series EV vs AC tracking. |
| **`Tooltips`** | Micro-Tooltips (EVM, Cost, Risk, WBS)| Interactive Hover Context | Instant 320x240 data-ink snapshots on visuals across all report pages. |

---

## ✍️ 11. Charter Authorization & Governance Sign-Off

By signing below, the governance steering committee approves the project charter, authorizing baseline execution, financial commitments, and EVM reporting thresholds:

```
__________________________________                    __________________________________
Frank Ellingsen                                       Commodore / Project Sponsor
Lead Project Controller & Delivery Lead               Forsvarsmateriell (FMA) / RNoN
Umoe Mandal AS                                        Royal Norwegian Navy

Date: 2025-01-31                                      Date: 2025-01-31
```

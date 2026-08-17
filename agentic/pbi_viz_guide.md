📘 Power BI Visual‑by‑Visual Formatting Guide
Construction + Earned Value Management Edition
This guide defines exact formatting rules for every major Power BI visual used in construction and EVM dashboards.

📋 0. Project Charter Header Strip & Governance Cards
Purpose
Unified program governance context across every stakeholder dashboard (Project Name, PM, Sponsor, Dates, BAC/EAC, Scope, Risks, Dependencies).

Formatting Rules
- Header Banner Textbox: Segoe UI Bold 13pt (`#1E3A5F`), Subtitle 9pt Regular (`#546E7A`). Background: `#F8F9FA` or Transparent.
- Charter Metadata Cards: Title 8pt (`#546E7A`), Value 12-14pt Semibold (`#1E3A5F`). Border: `#D0D3D4` 1px, radius 4px.
- Business Case & Scope Tables: Left-aligned text, right-aligned currency (NOK), muted borders, direct column data labels.

🧱 1. KPI Cards (CPI, SPI, CV, SV, % Complete)
Purpose
Instant status indicators for executives and PMO.

Formatting Rules
Background: White

Border: Light grey (#D0D3D4), radius 6

Title font: Segoe UI, 12 pt, #455A64

Value font: Segoe UI Semibold, 36–48 pt, #3A5F7D

Indicators:

Green (#2E7D32) = CPI/SPI ≥ 1

Yellow (#F9A825) = 0.95–1

Red (#C62828) = < 0.95

Tooltip: EVM tooltip (EV, PV, AC, CPI, SPI, CV, SV)

Best Use
Executive dashboards

PMO dashboards

Client status pages

📈 2. Line Chart (S‑Curve: PV vs EV vs AC)
Purpose
Core EVM performance visualization.

Formatting Rules
PV: Blue (#1E88E5), solid

EV: Green (#2E7D32), solid

AC: Orange (#F57C00), dashed

Stroke width: 2.5 px

Markers: Off

Axis font: Segoe UI, 11 pt, #455A64

Legend: Top, 11 pt

Tooltip: EVM tooltip

Background: White

Best Use
Executive summary

PMO performance pages

📊 3. Clustered Column Chart (Cost Variance, Productivity)
Purpose
Comparing actual vs planned vs forecast.

Formatting Rules
Planned: Grey (#D0D3D4)

Actual: Steel Blue (#3A5F7D)

Forecast: Orange (#F57C00)

Gap width: 20%

Data labels: On, 10 pt

Axis: 11 pt, #455A64

Tooltip: Cost Code tooltip

Best Use
Cost controller dashboards

Productivity tracking

🧮 4. Waterfall Chart (Cost: Baseline → Changes → Actual → Forecast)
Purpose
Shows cost evolution and contract exposure.

Formatting Rules
Increase: Red (#C62828)

Decrease: Green (#2E7D32)

Total: Steel Blue (#3A5F7D)

Connector lines: On

Data labels: On, bold

Category font: 11 pt

Best Use
Cost management

Change order reporting

🧱 5. Treemap (WBS Cost Breakdown)
Purpose
Visualizing cost distribution across WBS.

Formatting Rules
Color palette: Theme colors

Border: White, 1 px

Labels: 12 pt, bold

Tooltip: WBS tooltip

Best Use
PMO dashboards

Cost controller dashboards

🧰 6. Gantt Chart (Construction Schedule)
(Using MAQ or Gantt 2.0 visual)

Purpose
Construction schedule with critical path.

Formatting Rules
Critical path: Red (#C62828)

Non‑critical: Steel Blue (#3A5F7D)

Milestones: Orange (#F57C00)

Gridlines: Off

Task labels: 12 pt

Tooltip: Task tooltip (start, finish, float, predecessor)

Best Use
Project manager dashboards

Client schedule pages

🔥 7. Heatmap (Daily Progress, Manpower, Equipment)
Purpose
Site execution visualization.

Formatting Rules
Low: Light grey (#ECEFF1)

Medium: Blue (#1E88E5)

High: Green (#2E7D32)

Critical: Red (#C62828)

Labels: Off

Tooltip: Site progress tooltip

Best Use
Site manager dashboards

Daily reporting

🧱 8. Donut Chart (Cost Distribution)
Purpose
High‑level cost breakdown for clients.

Formatting Rules
Slice colors: Theme palette

Inner radius: 60%

Labels: Category + %

Legend: Right

Tooltip: Cost Code tooltip

Best Use
Client dashboards

Executive summaries

📋 9. Table / Matrix (Claims, Variations, Punch List)
Purpose
Detailed contract and site reporting.

Formatting Rules
Header: Segoe UI Semibold, 12 pt, #3A5F7D

Rows: Segoe UI, 11 pt, #455A64

Gridlines: Light grey (#D0D3D4)

Conditional formatting:

Red = overdue

Yellow = due soon

Green = completed

Tooltip: Row detail tooltip

Best Use
Cost control

Subcontractor management

HSE/Q

🧱 10. Scatter / Bubble Chart (Subcontractor Performance)
Purpose
Compare subcontractors by SPI, CPI, risk.

Formatting Rules
X‑axis: SPI

Y‑axis: CPI

Bubble size: Contract value

Bubble color:

Green = good

Yellow = watch

Red = critical

Labels: Off

Tooltip: Subcontractor tooltip

Best Use
PMO dashboards

Executive performance reviews

🧭 11. Map Visual (Site Logistics)
Purpose
Visualizing construction zones, crane positions, access routes.

Formatting Rules
Zones: Blue (#3A5F7D)

Restricted areas: Red (#C62828)

Material zones: Orange (#F57C00)

Labels: On

Tooltip: Area tooltip

Best Use
Site manager dashboards

Daily planning

🧠 12. Cards with States (Status Indicators)
Purpose
Traffic‑light indicators for schedule, cost, risk.

Formatting Rules
Green: #2E7D32

Yellow: #F9A825

Red: #C62828

Shape: Circle

Size: 20 px

Tooltip: Status tooltip

Best Use
Executive dashboards

PMO dashboards

🧩 13. Drillthrough Page Formatting
Purpose
Detailed analysis for WBS, subcontractor, cost code, area.

Formatting Rules
Back button: Top left

Header: Segoe UI Semibold, 16 pt

Layout:

Row 1: KPI cards

Row 2: Trend chart

Row 3: Table

Filters: Visible

Tooltip: Same as main page

🎯 14. Tooltip Page Formatting
Purpose
Small contextual info on hover.

Formatting Rules
Page size: 320 × 240

Background: Dark (#263238)

Font: White (#FFFFFF), 11 pt

Border: None

Visuals:

1–3 KPI cards

1 small line chart

1 table max

🏁 Final Notes
This guide ensures:

Consistency across all dashboards

Professional enterprise‑grade formatting

Clear EVM communication

Construction‑specific readability

Client‑friendly visuals

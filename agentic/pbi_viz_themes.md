📊 Power BI Visuals & Dashboards
Complete Guide with Tooltips, Drillthrough, and Construction/EVM Examples
This document provides a full catalog of Power BI visuals, dashboard layouts, tooltip pages, and drillthrough pages tailored for Earned Value Management (EVM) and construction projects.

🧭 1. Dashboard Architecture Overview
Power BI dashboards should be structured into three layers:

Main Report Pages  
High‑level visuals for executives, PMO, project managers, cost controllers, site managers, and clients.

Tooltip Pages  
Small, hidden pages that show contextual details when hovering over visuals.

Drillthrough Pages  
Detailed pages that open when the user right‑clicks a visual element (e.g., subcontractor, WBS item, cost code).

🏗️ 2. Recommended Power BI Visuals (Construction + EVM)
📈 Earned Value Visuals
S‑Curve (PV vs EV vs AC)

CPI/SPI Trend Line

Cost Variance (CV) & Schedule Variance (SV) Cards

EAC vs BAC Forecast Chart

Variance Cone (Forecast Uncertainty)

Earned Quantity Curves (Concrete, steel, piping, cable pulling)

🏢 Construction Execution Visuals
Gantt Chart (Custom Visual)

Milestone Trend Analysis (MTA)

Daily Progress Heatmap

Manpower Histogram

Equipment Utilization Chart

Weather Impact Log

Punch List Status

Site Logistics Map

💰 Cost & Contract Visuals
Cost Waterfall (Baseline → Changes → Actual → Forecast)

Cost Breakdown (Treemap)

Claims & Variations Register

Cash Flow Curve

Budget vs Actual vs Forecast

Subcontractor Performance Index (SPI/CPI)

🦺 HSE/Q Visuals
Safety KPI Cards (LTIF, TRIF, Near Misses)

HSE Trend Chart

Deviation Matrix

Inspection Compliance Chart

Quality NCR Trend

🧩 3. Dashboard Layout Templates
📐 Executive Dashboard
Code
Row 1: KPI Cards (CPI, SPI, % Complete, EAC vs BAC)
Row 2: S‑Curve | Cost Waterfall
Row 3: Risk Heatmap | Milestone Status Table
🛠️ PMO / Project Controls Dashboard
Code
Row 1: EV/PV/AC Trend | CPI/SPI Trend
Row 2: Variance Cone | Productivity Charts
Row 3: Subcontractor Performance | WBS Cost Breakdown
🏗️ Project Manager Dashboard
Code
Row 1: Gantt Chart | Milestone Trend
Row 2: Subcontractor Progress | Resource Allocation
Row 3: Risk Matrix | Weekly KPI Cards
🚧 Site Manager Dashboard
Code
Row 1: Daily Progress Heatmap | Manpower Histogram
Row 2: Equipment Utilization | Weather Impact
Row 3: Punch List | Inspection Flow
💰 Cost Controller Dashboard
Code
Row 1: Cost Waterfall | CPI Trend
Row 2: EAC Forecast | Cost Breakdown
Row 3: Claims Register | Cash Flow Curve
🧠 4. Tooltip Pages (Power BI)
Tooltip pages are small (320x240) hidden pages that appear when hovering over visuals.

🎯 Best Practices
Keep tooltips minimal (3–5 fields max).

Use dark background for contrast.

Use DAX measures only (no raw columns).

Add icons for clarity (e.g., cost, schedule, risk).

🛠️ Recommended Tooltip Types

1. EVM Tooltip
   Fields:

EV

PV

AC

CPI

SPI

Variance (CV/SV)

Used on:

S‑curve

KPI cards

Trend lines

2. Subcontractor Tooltip
   Fields:

Subcontractor name

Work package

% complete

Approved quantities

Pending inspections

Used on:

Subcontractor performance charts

WBS treemap

3. Cost Code Tooltip
   Fields:

Cost code

Budget

Actual

Forecast

Variations

Used on:

Cost waterfall

Cost breakdown

4. Site Progress Tooltip
   Fields:

Area

Daily progress

Manpower

Equipment

Used on:

Heatmaps

Site maps

🔍 5. Drillthrough Pages (Power BI)
Drillthrough pages allow users to right‑click and open detailed views.

🎯 Best Practices
Use one drillthrough field per page (e.g., Subcontractor, WBS, Cost Code).

Include breadcrumb navigation (Back button).

Add filters for date, area, work package.

Use detailed tables + visuals.

🛠️ Recommended Drillthrough Pages

1. Subcontractor Drillthrough
   Visuals:

KPI cards (SPI, CPI, % complete)

Progress curve

Inspection status

Material delivery tracking

Punch list table

Drillthrough field:

Subcontractor

2. WBS Drillthrough
   Visuals:

Cost breakdown

Earned quantity curve

Variance table

Productivity chart

Drillthrough field:

WBS ID

3. Cost Code Drillthrough
   Visuals:

Budget vs Actual vs Forecast

Variations log

Cash flow

Cost trend

Drillthrough field:

Cost Code

4. Area / Location Drillthrough
   Visuals:

Daily progress heatmap

Manpower

Equipment

Issues & risks

Drillthrough field:

Area

🧮 6. Useful DAX Measures (EVM)
DAX
CPI = DIVIDE([EV], [AC])
SPI = DIVIDE([EV], [PV])
CV = [EV] - [AC]
SV = [EV] - [PV]
EAC = [AC] + ([BAC] - [EV]) / [CPI]
VAC = [BAC] - [EAC]
🎨 7. Visual Formatting Best Practices
Colors
Green = On track

Yellow = Watch

Red = Critical

Blue = Forecast / Planned

Fonts
Use Segoe UI or DIN

KPI cards: 36–48 pt

Axis labels: 10–12 pt

Layout
Use consistent spacing

Align visuals to a 12‑column grid

Use themes for consistency

📁 8. Folder Structure for PBIP Projects
Code
ProjectDashboard.pbip
├── Report/
│ ├── report.json
│ ├── definition.pbir
│ ├── Tooltips/
│ ├── Drillthrough/
│ └── Pages/
├── SemanticModel/
│ ├── model.tmdl
│ ├── tables/
│ └── relationships.tmdl
└── StaticResources/
├── themes/
└── icons/
🧱 9. Construction‑Specific Examples
Concrete Progress Tooltip
Planned m³

Actual m³

Daily rate

Productivity index

Steel Installation Drillthrough
Tonnage installed

Weld inspections

NCRs

Manpower curve

Weather Delay Tooltip
Rain hours

Wind speed

Impact on critical path

🏁 10. Summary
This Markdown file gives you:

Full list of Power BI visuals for construction & EVM

Complete dashboard layouts

Ready‑to‑use tooltip pages

Fully structured drillthrough pages

DAX measures

PBIP folder structure

Construction‑specific examples

{
"name": "Construction EVM Theme",
"dataColors": [
"#3A5F7D",
"#D0D3D4",
"#F57C00",
"#C62828",
"#2E7D32",
"#455A64",
"#1E88E5",
"#8E24AA",
"#43A047"
],

"background": "#FFFFFF",
"foreground": "#3A5F7D",
"tableAccent": "#F57C00",

"visualStyles": {
"_": {
"_": {
"color": { "expression": { "Solid": { "color": "#3A5F7D" } } },
"fontFamily": "Segoe UI",
"fontSize": 12
}
},

    "card": {
      "*": {
        "background": { "expression": { "Solid": { "color": "#FFFFFF" } } },
        "border": { "color": "#D0D3D4", "radius": 6, "weight": 1 },
        "title": {
          "color": { "expression": { "Solid": { "color": "#455A64" } } },
          "fontSize": 12
        },
        "labels": {
          "color": { "expression": { "Solid": { "color": "#3A5F7D" } } },
          "fontSize": 20,
          "fontFamily": "Segoe UI Semibold"
        }
      }
    },

    "clusteredColumnChart": {
      "*": {
        "dataPoint": {
          "defaultColor": { "color": "#3A5F7D" },
          "fill": { "color": "#3A5F7D" }
        },
        "axis": {
          "color": { "expression": { "Solid": { "color": "#455A64" } } },
          "fontSize": 11
        }
      }
    },

    "lineChart": {
      "*": {
        "dataPoint": {
          "defaultColor": { "color": "#1E88E5" }
        },
        "legend": {
          "titleColor": { "expression": { "Solid": { "color": "#455A64" } } },
          "fontSize": 11
        }
      }
    },

    "pieChart": {
      "*": {
        "dataPoint": {
          "defaultColor": { "color": "#F57C00" }
        }
      }
    },

    "tableEx": {
      "*": {
        "grid": {
          "outlineColor": "#D0D3D4",
          "outlineWeight": 1
        },
        "header": {
          "fontFamily": "Segoe UI Semibold",
          "fontSize": 12,
          "color": { "expression": { "Solid": { "color": "#3A5F7D" } } }
        },
        "values": {
          "fontSize": 11,
          "color": { "expression": { "Solid": { "color": "#455A64" } } }
        }
      }
    }

},

"textClasses": {
"title": {
"fontFamily": "Segoe UI Semibold",
"fontSize": 14,
"color": "#3A5F7D"
},
"header": {
"fontFamily": "Segoe UI",
"fontSize": 12,
"color": "#455A64"
},
"callout": {
"fontFamily": "Segoe UI",
"fontSize": 20,
"color": "#3A5F7D"
}
},

"colorPalette": {
"primary": "#3A5F7D",
"secondary": "#D0D3D4",
"accent": "#F57C00",
"critical": "#C62828",
"success": "#2E7D32"
},

"statusColors": {
"onTrack": "#2E7D32",
"atRisk": "#F9A825",
"delayed": "#C62828"
}
}

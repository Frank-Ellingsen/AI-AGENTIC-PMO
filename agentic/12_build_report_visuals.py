"""
Power BI PBIP Report Visuals Generator
Generates full visual containers across the 4 report pages adhering to Edward Tufte's data-ink ratio:
1. Executive Summary & KPI Health
2. EVM S-Curve & Work Package Performance
3. Risk Matrix & Contingency Exposure
4. VOR Commercial Governance & Change Log
"""

import json
from pathlib import Path

def make_textbox(x, y, w, h, z, title_text, font_size=16, is_bold=True, subtitle_text=None):
    text_content = f"<span style='font-size: {font_size}pt; font-family: Segoe UI Semibold; color: #1E3A5F;'><b>{title_text}</b></span>"
    if subtitle_text:
        text_content += f"<br/><span style='font-size: 9pt; font-family: Segoe UI; color: #546E7A;'>{subtitle_text}</span>"
        
    config = {
        "name": f"tb_{x}_{y}",
        "layouts": [{"id": 0, "position": {"x": x, "y": y, "width": w, "height": h, "z": z}}],
        "singleVisual": {
            "visualType": "textbox",
            "objects": {
                "general": [{"properties": {"paragraphs": [{"textRuns": [{"value": text_content}]}]}}]
            }
        }
    }
    return {
        "x": x, "y": y, "z": z, "width": w, "height": h,
        "config": json.dumps(config)
    }

def make_kpi_card(x, y, w, h, z, measure_name, title_override=None):
    config = {
        "name": f"card_{measure_name}",
        "layouts": [{"id": 0, "position": {"x": x, "y": y, "width": w, "height": h, "z": z}}],
        "singleVisual": {
            "visualType": "card",
            "projections": {
                "Values": [{"queryRef": f"_Measures.{measure_name}"}]
            },
            "prototypeQuery": {
                "Version": 2,
                "From": [{"Name": "m", "Entity": "_Measures", "Type": 0}],
                "Select": [{"Measure": {"Expression": {"SourceRef": {"Source": "m"}}, "Property": measure_name}, "Name": f"_Measures.{measure_name}"}]
            },
            "objects": {
                "labels": [{"properties": {"fontSize": {"expr": {"Literal": {"Value": "16D"}}}, "color": {"solid": {"color": "#1E3A5F"}}}}],
                "categoryLabels": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}, "fontSize": {"expr": {"Literal": {"Value": "8D"}}}, "color": {"solid": {"color": "#546E7A"}}}}]
            }
        }
    }
    return {
        "x": x, "y": y, "z": z, "width": w, "height": h,
        "config": json.dumps(config)
    }

def make_table_visual(x, y, w, h, z, title, columns_and_measures):
    # columns_and_measures: list of tuples (entity, name, is_measure)
    projections = []
    selects = []
    from_dict = {}
    
    for entity, name, is_measure in columns_and_measures:
        alias = entity.lower()[:3]
        if alias not in from_dict:
            from_dict[alias] = entity
            
        ref = f"{entity}.{name}"
        projections.append({"queryRef": ref})
        if is_measure:
            selects.append({"Measure": {"Expression": {"SourceRef": {"Source": alias}}, "Property": name}, "Name": ref})
        else:
            selects.append({"Column": {"Expression": {"SourceRef": {"Source": alias}}, "Property": name}, "Name": ref})
            
    from_list = [{"Name": alias, "Entity": entity, "Type": 0} for alias, entity in from_dict.items()]
    
    config = {
        "name": f"tbl_{x}_{y}",
        "layouts": [{"id": 0, "position": {"x": x, "y": y, "width": w, "height": h, "z": z}}],
        "singleVisual": {
            "visualType": "tableEx",
            "projections": {"Values": projections},
            "prototypeQuery": {
                "Version": 2,
                "From": from_list,
                "Select": selects
            },
            "objects": {
                "title": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}, "text": {"expr": {"Literal": {"Value": f"'{title}'"}}}, "fontSize": {"expr": {"Literal": {"Value": "10D"}}}, "fontColor": {"solid": {"color": "#1E3A5F"}}}}]
            }
        }
    }
    return {
        "x": x, "y": y, "z": z, "width": w, "height": h,
        "config": json.dumps(config)
    }

def make_line_chart(x, y, w, h, z, title, category_col, measures):
    projections = {
        "Category": [{"queryRef": f"{category_col[0]}.{category_col[1]}"}],
        "Y": [{"queryRef": f"_Measures.{m}"} for m in measures]
    }
    
    selects = [
        {"Column": {"Expression": {"SourceRef": {"Source": "d"}}, "Property": category_col[1]}, "Name": f"{category_col[0]}.{category_col[1]}"}
    ]
    for m in measures:
        selects.append({"Measure": {"Expression": {"SourceRef": {"Source": "m"}}, "Property": m}, "Name": f"_Measures.{m}"})
        
    config = {
        "name": f"chart_{x}_{y}",
        "layouts": [{"id": 0, "position": {"x": x, "y": y, "width": w, "height": h, "z": z}}],
        "singleVisual": {
            "visualType": "lineChart",
            "projections": projections,
            "prototypeQuery": {
                "Version": 2,
                "From": [{"Name": "d", "Entity": category_col[0], "Type": 0}, {"Name": "m", "Entity": "_Measures", "Type": 0}],
                "Select": selects
            },
            "objects": {
                "title": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}, "text": {"expr": {"Literal": {"Value": f"'{title}'"}}}, "fontSize": {"expr": {"Literal": {"Value": "10D"}}}, "fontColor": {"solid": {"color": "#1E3A5F"}}}}]
            }
        }
    }
    return {
        "x": x, "y": y, "z": z, "width": w, "height": h,
        "config": json.dumps(config)
    }

def make_column_chart(x, y, w, h, z, title, category_col, measure_name):
    config = {
        "name": f"barchart_{x}_{y}",
        "layouts": [{"id": 0, "position": {"x": x, "y": y, "width": w, "height": h, "z": z}}],
        "singleVisual": {
            "visualType": "clusteredColumnChart",
            "projections": {
                "Category": [{"queryRef": f"{category_col[0]}.{category_col[1]}"}],
                "Y": [{"queryRef": f"_Measures.{measure_name}"}]
            },
            "prototypeQuery": {
                "Version": 2,
                "From": [{"Name": "d", "Entity": category_col[0], "Type": 0}, {"Name": "m", "Entity": "_Measures", "Type": 0}],
                "Select": [
                    {"Column": {"Expression": {"SourceRef": {"Source": "d"}}, "Property": category_col[1]}, "Name": f"{category_col[0]}.{category_col[1]}"},
                    {"Measure": {"Expression": {"SourceRef": {"Source": "m"}}, "Property": measure_name}, "Name": f"_Measures.{measure_name}"}
                ]
            },
            "objects": {
                "title": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}, "text": {"expr": {"Literal": {"Value": f"'{title}'"}}}, "fontSize": {"expr": {"Literal": {"Value": "10D"}}}, "fontColor": {"solid": {"color": "#1E3A5F"}}}}]
            }
        }
    }
    return {
        "x": x, "y": y, "z": z, "width": w, "height": h,
        "config": json.dumps(config)
    }

def make_slicer(x, y, w, h, z, entity, col_name, title):
    config = {
        "name": f"slicer_{col_name}",
        "layouts": [{"id": 0, "position": {"x": x, "y": y, "width": w, "height": h, "z": z}}],
        "singleVisual": {
            "visualType": "slicer",
            "projections": {"Values": [{"queryRef": f"{entity}.{col_name}"}]},
            "prototypeQuery": {
                "Version": 2,
                "From": [{"Name": "s", "Entity": entity, "Type": 0}],
                "Select": [{"Column": {"Expression": {"SourceRef": {"Source": "s"}}, "Property": col_name}, "Name": f"{entity}.{col_name}"}]
            },
            "objects": {
                "header": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}, "text": {"expr": {"Literal": {"Value": f"'{title}'"}}}, "textSize": {"expr": {"Literal": {"Value": "8D"}}}}}],
                "data": [{"properties": {"mode": {"expr": {"Literal": {"Value": "'Dropdown'"}}}}}]
            }
        }
    }
    return {
        "x": x, "y": y, "z": z, "width": w, "height": h,
        "config": json.dumps(config)
    }

def build_full_report():
    base_dir = Path(__file__).resolve().parent.parent
    report_file = base_dir / "PMO_Model.Report" / "report.json"
    
    # --------------------------------------------------------------------------
    # PAGE 1: Executive Summary
    # --------------------------------------------------------------------------
    page1_visuals = [
        # Title & Slicers
        make_textbox(20, 15, 680, 50, 0, "Skjold-Class Stealth Fast Patrol MTB — Executive Summary", 14, True, "Project Controller EVM Overview | Umoe Mandal | Capacity FTL64"),
        make_slicer(720, 15, 170, 50, 1, "Dim_Date", "Year_Month", "Cut-Off Period"),
        make_slicer(900, 15, 170, 50, 2, "Dim_WBS", "WBS_L1", "WBS Level 1"),
        make_slicer(1080, 15, 180, 50, 3, "Dim_WBS", "CAM", "CAM"),
        
        # Row 1: KPI Cards (y: 75, h: 75)
        make_kpi_card(20, 75, 170, 75, 10, "BAC"),
        make_kpi_card(200, 75, 170, 75, 11, "EV_Cumulative"),
        make_kpi_card(380, 75, 170, 75, 12, "AC_Cumulative"),
        make_kpi_card(560, 75, 135, 75, 13, "CPI"),
        make_kpi_card(705, 75, 135, 75, 14, "SPI"),
        make_kpi_card(850, 75, 140, 75, 15, "TCPI_BAC"),
        make_kpi_card(1000, 75, 135, 75, 16, "EAC"),
        make_kpi_card(1145, 75, 115, 75, 17, "VAC"),
        
        # Main Visuals (y: 160)
        make_line_chart(20, 160, 680, 300, 20, "Cumulative EVM S-Curve (PV vs EV vs AC)", ("Dim_Date", "Year_Month"), ["PV_Cumulative", "EV_Cumulative", "AC_Cumulative"]),
        make_line_chart(710, 160, 550, 300, 21, "Cost & Schedule Indices Trajectory (CPI / SPI)", ("Dim_Date", "Year_Month"), ["CPI", "SPI"]),
        
        # Bottom Table (y: 470, h: 235)
        make_table_visual(
            20, 470, 1240, 235, 30,
            "Control Account Performance Summary by Subsystem",
            [
                ("Dim_WBS", "WBS_Code", False),
                ("Dim_WBS", "WBS_L1", False),
                ("Dim_WBS", "CAM", False),
                ("_Measures", "BAC", True),
                ("_Measures", "PV_Cumulative", True),
                ("_Measures", "EV_Cumulative", True),
                ("_Measures", "AC_Cumulative", True),
                ("_Measures", "CV", True),
                ("_Measures", "SV", True),
                ("_Measures", "CPI", True),
                ("_Measures", "SPI", True),
                ("_Measures", "EAC", True),
                ("_Measures", "VAC", True),
            ]
        )
    ]
    
    # --------------------------------------------------------------------------
    # PAGE 2: EVM S-Curve & Variances
    # --------------------------------------------------------------------------
    page2_visuals = [
        make_textbox(20, 15, 900, 45, 0, "Earned Value Management — S-Curve & Variance Analysis", 14, True, "Detailed Monthly Spend & Progress Trajectory"),
        make_slicer(940, 15, 320, 45, 1, "Dim_Date", "Year_Month", "Reporting Period"),
        
        # Row 1: KPI Cards
        make_kpi_card(20, 65, 230, 75, 10, "PV_Cumulative"),
        make_kpi_card(260, 65, 230, 75, 11, "EV_Cumulative"),
        make_kpi_card(500, 65, 230, 75, 12, "AC_Cumulative"),
        make_kpi_card(740, 65, 250, 75, 13, "CV"),
        make_kpi_card(1000, 65, 260, 75, 14, "SV"),
        
        # Charts
        make_line_chart(20, 150, 750, 310, 20, "Cumulative Project S-Curve Performance", ("Dim_Date", "Year_Month"), ["PV_Cumulative", "EV_Cumulative", "AC_Cumulative"]),
        make_line_chart(780, 150, 480, 310, 21, "Monthly Performance Indices (CPI & SPI)", ("Dim_Date", "Year_Month"), ["CPI", "SPI"]),
        
        # Bottom Table: Work Package Variance Breakdown
        make_table_visual(
            20, 470, 1240, 235, 30,
            "Work Package Performance & Forecast Matrix",
            [
                ("Dim_WBS", "Task_ID", False),
                ("Dim_WBS", "Task_Name", False),
                ("Dim_WBS", "CAM", False),
                ("_Measures", "BAC", True),
                ("_Measures", "EV_Cumulative", True),
                ("_Measures", "AC_Cumulative", True),
                ("_Measures", "CV", True),
                ("_Measures", "SV", True),
                ("_Measures", "CV_%", True),
                ("_Measures", "SV_%", True),
                ("_Measures", "CPI", True),
                ("_Measures", "SPI", True),
                ("_Measures", "EAC", True)
            ]
        )
    ]
    
    # --------------------------------------------------------------------------
    # PAGE 3: Risk & EMV Exposure
    # --------------------------------------------------------------------------
    page3_visuals = [
        make_textbox(20, 15, 900, 45, 0, "Risk Register & Probabilistic EMV Exposure", 14, True, "Cost & Schedule Risk Impact on Project Baseline"),
        make_slicer(940, 15, 320, 45, 1, "Fact_Risk_Register", "Risk_Status", "Filter Risk Status"),
        
        # KPI Cards
        make_kpi_card(20, 65, 230, 75, 10, "Active_Risks_Count"),
        make_kpi_card(260, 65, 240, 75, 11, "Active_Risk_EMV"),
        make_kpi_card(510, 65, 240, 75, 12, "Total_EMV"),
        make_kpi_card(760, 65, 240, 75, 13, "Max_Risk_Schedule_Delay_Days"),
        make_kpi_card(1010, 65, 250, 75, 14, "Weighted_Risk_Cost_Exposure"),
        
        # Charts
        make_column_chart(20, 150, 600, 290, 20, "Active Risk EMV by Category", ("Fact_Risk_Register", "Risk_Category"), "Active_Risk_EMV"),
        make_column_chart(630, 150, 630, 290, 21, "Schedule Delay Exposure by Risk Item (Days)", ("Fact_Risk_Register", "Risk_ID"), "Max_Risk_Schedule_Delay_Days"),
        
        # Table
        make_table_visual(
            20, 450, 1240, 255, 30,
            "Comprehensive Project Risk Log & Mitigation Actions",
            [
                ("Fact_Risk_Register", "Risk_ID", False),
                ("Fact_Risk_Register", "Task_ID", False),
                ("Fact_Risk_Register", "Risk_Category", False),
                ("Fact_Risk_Register", "Risk_Description", False),
                ("Fact_Risk_Register", "Probability_Score", False),
                ("Fact_Risk_Register", "Cost_Impact_Expected", False),
                ("Fact_Risk_Register", "EMV", False),
                ("Fact_Risk_Register", "Schedule_Delay_Days", False),
                ("Fact_Risk_Register", "Risk_Status", False),
                ("Fact_Risk_Register", "Owner_CAM", False),
                ("Fact_Risk_Register", "Mitigation_Plan", False)
            ]
        )
    ]
    
    # --------------------------------------------------------------------------
    # PAGE 4: VOR Commercial Governance
    # --------------------------------------------------------------------------
    page4_visuals = [
        make_textbox(20, 15, 900, 45, 0, "Variation Order Requests (VOR) & Commercial Governance", 14, True, "Contractual Scope Changes & Budget Baseline Adjustments"),
        make_slicer(940, 15, 320, 45, 1, "Fact_Change_Request_VOR", "Status", "Filter VOR Status"),
        
        # KPI Cards
        make_kpi_card(20, 65, 160, 75, 10, "VOR_Total_Count"),
        make_kpi_card(190, 65, 170, 75, 11, "VOR_Approved_Count"),
        make_kpi_card(370, 65, 170, 75, 12, "VOR_Pending_Count"),
        make_kpi_card(550, 65, 210, 75, 13, "VOR_Total_Claimed_Cost"),
        make_kpi_card(770, 65, 210, 75, 14, "VOR_Total_Approved_Cost"),
        make_kpi_card(990, 65, 130, 75, 15, "VOR_Approval_Rate_%"),
        make_kpi_card(1130, 65, 130, 75, 16, "Adjusted_BAC_with_VOR"),
        
        # Charts
        make_column_chart(20, 150, 600, 290, 20, "Approved Variation Impact by Type (NOK)", ("Fact_Change_Request_VOR", "VOR_Type"), "VOR_Total_Approved_Cost"),
        make_column_chart(630, 150, 630, 290, 21, "Approved Schedule Extensions by VOR (Days)", ("Fact_Change_Request_VOR", "VOR_ID"), "VOR_Total_Schedule_Impact_Days"),
        
        # Table
        make_table_visual(
            20, 450, 1240, 255, 30,
            "Variation Order & Change Request Register",
            [
                ("Fact_Change_Request_VOR", "VOR_ID", False),
                ("Fact_Change_Request_VOR", "Task_ID", False),
                ("Fact_Change_Request_VOR", "VOR_Title", False),
                ("Fact_Change_Request_VOR", "VOR_Type", False),
                ("Fact_Change_Request_VOR", "Status", False),
                ("Fact_Change_Request_VOR", "Cost_Impact_Claimed", False),
                ("Fact_Change_Request_VOR", "Cost_Impact_Approved", False),
                ("Fact_Change_Request_VOR", "Schedule_Impact_Days", False),
                ("Fact_Change_Request_VOR", "Approved_Date", False)
            ]
        )
    ]
    
    report_structure = {
        "config": json.dumps({
            "version": "5.50",
            "themeCollection": {
                "baseTheme": {
                    "name": "pmo_tufte_theme",
                    "version": "1.0",
                    "type": 2
                }
            },
            "activeSectionIndex": 0,
            "defaultDrillFilterOtherVisuals": True
        }),
        "layoutOptimization": 0,
        "resourcePackages": [
            {
                "resourcePackage": {
                    "disabled": False,
                    "items": [
                        {
                            "name": "pmo_tufte_theme",
                            "path": "BaseThemes/pmo_tufte_theme.json",
                            "type": 202
                        }
                    ],
                    "name": "SharedResources",
                    "type": 2
                }
            }
        ],
        "sections": [
            {
                "name": "Section_Executive_Summary",
                "displayName": "Executive Summary",
                "ordinal": 0,
                "width": 1280,
                "height": 720,
                "displayOption": 1,
                "visualContainers": page1_visuals
            },
            {
                "name": "Section_EVM_SCurve",
                "displayName": "EVM S-Curve & Variances",
                "ordinal": 1,
                "width": 1280,
                "height": 720,
                "displayOption": 1,
                "visualContainers": page2_visuals
            },
            {
                "name": "Section_Risk_Governance",
                "displayName": "Risk & EMV Exposure",
                "ordinal": 2,
                "width": 1280,
                "height": 720,
                "displayOption": 1,
                "visualContainers": page3_visuals
            },
            {
                "name": "Section_VOR_Governance",
                "displayName": "VOR Change Log",
                "ordinal": 3,
                "width": 1280,
                "height": 720,
                "displayOption": 1,
                "visualContainers": page4_visuals
            }
        ]
    }
    
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump(report_structure, f, indent=2)
        
    print(f"[SUCCESS] Built {len(page1_visuals) + len(page2_visuals) + len(page3_visuals) + len(page4_visuals)} visual containers across 4 report pages.")
    print(f"Report JSON written to: {report_file}")

if __name__ == "__main__":
    build_full_report()

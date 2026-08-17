"""
Complete Enterprise PBIP Report Generator matching agentic/pbi_template/pbi_project_pbib.md:
- Page 0: Project Charter & Strategic Governance Baseline
- 8 Main Stakeholder Dashboards with Integrated Project Charter Header Strips
- 2 Drillthrough Pages (CAM & WBS Task Level)
- 4 Contextual Tooltip Pages (EVM, Cost, Risk, WBS)
- Full Construction EVM Theme JSON
- Red Dashed Status Date Line at 2026-06
- Direct Variance Data Labels & Projections
"""

import json
import shutil
from pathlib import Path

SCHEMA_PAGE = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.1.0/schema.json"
SCHEMA_VISUAL = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/1.4.0/schema.json"

STATUS_DATE_LINE = {
    "properties": {
        "show": {"expr": {"Literal": {"Value": "true"}}},
        "value": {"expr": {"Literal": {"Value": "'2026-06'"}}},
        "lineColor": {"solid": {"color": "#C62828"}},
        "lineStyle": {"expr": {"Literal": {"Value": "'dashed'"}}},
        "dataLabel": {
            "show": {"expr": {"Literal": {"Value": "true"}}},
            "text": {"expr": {"Literal": {"Value": "'Status Date (2026-06)'"}}},
            "color": {"solid": {"color": "#C62828"}}
        }
    }
}

CHARTER_HEADER_TITLE = "Skjold-Class MTB Refit | PM: Frank Ellingsen | Sponsor: FMA / RNoN | Baseline: 2025-01–2026-12 (Status: 2026-06) | BAC: 766.0M NOK | Adj BAC: 783.7M NOK | EAC: 805.5M NOK"

def write_page(pages_dir: Path, page_name: str, display_name: str, width=1280, height=720, page_type=None, is_hidden=False):
    p_dir = pages_dir / page_name
    shutil.rmtree(p_dir, ignore_errors=True)
    p_dir.mkdir(parents=True, exist_ok=True)
    
    page_def = {
        "$schema": SCHEMA_PAGE,
        "name": page_name,
        "displayName": display_name,
        "displayOption": "ActualSize" if page_type == "Tooltip" else "FitToPage",
        "height": height,
        "width": width
    }
    if page_type:
        page_def["type"] = page_type
    if is_hidden:
        page_def["visibility"] = "HiddenInViewMode"
        
    with open(p_dir / "page.json", "w", encoding="utf-8") as f:
        json.dump(page_def, f, indent=2)
    return p_dir

def write_visual(page_dir: Path, visual_id: str, visual_def: dict):
    v_dir = page_dir / "visuals" / visual_id
    v_dir.mkdir(parents=True, exist_ok=True)
    with open(v_dir / "visual.json", "w", encoding="utf-8") as f:
        json.dump(visual_def, f, indent=2)

def make_textbox(visual_id, x, y, w, h, z, text, font_size="11pt", text_color="#1E3A5F"):
    return {
        "$schema": SCHEMA_VISUAL,
        "name": visual_id,
        "position": {"x": x, "y": y, "z": z, "width": w, "height": h},
        "visual": {
            "visualType": "textbox",
            "objects": {
                "general": [
                    {
                        "properties": {
                            "paragraphs": [
                                {
                                    "textRuns": [
                                        {
                                            "value": text,
                                            "textStyle": {
                                                "fontWeight": "bold",
                                                "fontSize": font_size,
                                                "color": text_color
                                            }
                                        }
                                    ]
                                }
                            ]
                        }
                    }
                ]
            }
        }
    }

def make_header_textbox(visual_id, x, y, w, h, z, page_title):
    return {
        "$schema": SCHEMA_VISUAL,
        "name": visual_id,
        "position": {"x": x, "y": y, "z": z, "width": w, "height": h},
        "visual": {
            "visualType": "textbox",
            "objects": {
                "general": [
                    {
                        "properties": {
                            "paragraphs": [
                                {
                                    "textRuns": [
                                        {
                                            "value": page_title,
                                            "textStyle": {
                                                "fontWeight": "bold",
                                                "fontSize": "13pt",
                                                "color": "#1E3A5F"
                                            }
                                        }
                                    ]
                                },
                                {
                                    "textRuns": [
                                        {
                                            "value": "Project Charter Baseline: Skjold-Class MTB Refit | PM: Frank Ellingsen | Sponsor: FMA / RNoN | 2025-01–2026-12 | BAC: 766.0M | Adj BAC: 783.7M | EAC: 805.5M NOK",
                                            "textStyle": {
                                                "fontWeight": "normal",
                                                "fontSize": "9pt",
                                                "color": "#546E7A"
                                            }
                                        }
                                    ]
                                }
                            ]
                        }
                    }
                ]
            }
        }
    }

def make_rich_textbox(visual_id, x, y, w, h, z, paragraphs_data):
    paragraphs = []
    for p in paragraphs_data:
        text_runs = []
        for item in p:
            if len(item) == 4:
                text, size, bold, color = item
            else:
                text = item[0]
                size = "10pt"
                bold = False
                color = "#2C3E50"
            text_runs.append({
                "value": text,
                "textStyle": {
                    "fontFamily": "Segoe UI",
                    "fontSize": size,
                    "fontWeight": "bold" if bold else "normal",
                    "color": color
                }
            })
        paragraphs.append({"textRuns": text_runs})

    return {
        "$schema": SCHEMA_VISUAL,
        "name": visual_id,
        "position": {"x": x, "y": y, "z": z, "width": w, "height": h},
        "visual": {
            "visualType": "textbox",
            "objects": {
                "general": [
                    {
                        "properties": {
                            "paragraphs": paragraphs
                        }
                    }
                ]
            }
        }
    }

def make_card(visual_id, x, y, w, h, z, measure_name):
    return {
        "$schema": SCHEMA_VISUAL,
        "name": visual_id,
        "position": {"x": x, "y": y, "z": z, "width": w, "height": h},
        "visual": {
            "visualType": "card",
            "query": {
                "queryState": {
                    "Values": {
                        "projections": [
                            {
                                "field": {
                                    "Measure": {
                                        "Expression": {"SourceRef": {"Entity": "_Measures"}},
                                        "Property": measure_name
                                    }
                                },
                                "queryRef": f"_Measures.{measure_name}"
                            }
                        ]
                    }
                }
            }
        }
    }

def make_line_chart_with_variances(visual_id, x, y, w, h, z, category_entity, category_prop, measures):
    return {
        "$schema": SCHEMA_VISUAL,
        "name": visual_id,
        "position": {"x": x, "y": y, "z": z, "width": w, "height": h},
        "visual": {
            "visualType": "lineChart",
            "query": {
                "queryState": {
                    "Category": {
                        "projections": [
                            {
                                "field": {
                                    "Column": {
                                        "Expression": {"SourceRef": {"Entity": category_entity}},
                                        "Property": category_prop
                                    }
                                },
                                "queryRef": f"{category_entity}.{category_prop}"
                            }
                        ]
                    },
                    "Y": {
                        "projections": [
                            {
                                "field": {
                                    "Measure": {
                                        "Expression": {"SourceRef": {"Entity": "_Measures"}},
                                        "Property": m
                                    }
                                },
                                "queryRef": f"_Measures.{m}"
                            }
                            for m in measures
                        ]
                    },
                    "Tooltips": {
                        "projections": [
                            {
                                "field": {
                                    "Measure": {
                                        "Expression": {"SourceRef": {"Entity": "_Measures"}},
                                        "Property": "CV"
                                    }
                                },
                                "queryRef": "_Measures.CV"
                            },
                            {
                                "field": {
                                    "Measure": {
                                        "Expression": {"SourceRef": {"Entity": "_Measures"}},
                                        "Property": "SV"
                                    }
                                },
                                "queryRef": "_Measures.SV"
                            },
                            {
                                "field": {
                                    "Measure": {
                                        "Expression": {"SourceRef": {"Entity": "_Measures"}},
                                        "Property": "CV_Data_Label"
                                    }
                                },
                                "queryRef": "_Measures.CV_Data_Label"
                            },
                            {
                                "field": {
                                    "Measure": {
                                        "Expression": {"SourceRef": {"Entity": "_Measures"}},
                                        "Property": "SV_Data_Label"
                                    }
                                },
                                "queryRef": "_Measures.SV_Data_Label"
                            },
                            {
                                "field": {
                                    "Measure": {
                                        "Expression": {"SourceRef": {"Entity": "_Measures"}},
                                        "Property": "CPI"
                                    }
                                },
                                "queryRef": "_Measures.CPI"
                            },
                            {
                                "field": {
                                    "Measure": {
                                        "Expression": {"SourceRef": {"Entity": "_Measures"}},
                                        "Property": "SPI"
                                    }
                                },
                                "queryRef": "_Measures.SPI"
                            }
                        ]
                    }
                }
            },
            "objects": {
                "xConstantLine": [STATUS_DATE_LINE],
                "dataLabels": [
                    {
                        "properties": {
                            "show": {"expr": {"Literal": {"Value": "true"}}},
                            "fontSize": {"expr": {"Literal": {"Value": "8D"}}},
                            "labelPosition": {"expr": {"Literal": {"Value": "'Above'"}}}
                        }
                    }
                ],
                "grid": [{"properties": {"gridVertical": {"expr": {"Literal": {"Value": "false"}}}}}]
            }
        }
    }

def make_column_chart(visual_id, x, y, w, h, z, category_entity, category_prop, measures, add_status_line=False):
    visual_obj = {
        "dataLabels": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}, "fontSize": {"expr": {"Literal": {"Value": "8D"}}}}}],
        "grid": [{"properties": {"gridVertical": {"expr": {"Literal": {"Value": "false"}}}}}],
        "categoryAxis": [{"properties": {"showAxisTitle": {"expr": {"Literal": {"Value": "false"}}}}}]
    }
    if add_status_line or category_entity == "Dim_Date":
        visual_obj["xConstantLine"] = [STATUS_DATE_LINE]

    return {
        "$schema": SCHEMA_VISUAL,
        "name": visual_id,
        "position": {"x": x, "y": y, "z": z, "width": w, "height": h},
        "visual": {
            "visualType": "clusteredColumnChart",
            "query": {
                "queryState": {
                    "Category": {
                        "projections": [
                            {
                                "field": {
                                    "Column": {
                                        "Expression": {"SourceRef": {"Entity": category_entity}},
                                        "Property": category_prop
                                    }
                                },
                                "queryRef": f"{category_entity}.{category_prop}"
                            }
                        ]
                    },
                    "Y": {
                        "projections": [
                            {
                                "field": {
                                    "Measure": {
                                        "Expression": {"SourceRef": {"Entity": "_Measures"}},
                                        "Property": m
                                    }
                                },
                                "queryRef": f"_Measures.{m}"
                            }
                            for m in measures
                        ]
                    }
                }
            },
            "objects": visual_obj
        }
    }

def make_scatter_risk_matrix(visual_id, x, y, w, h, z):
    return {
        "$schema": SCHEMA_VISUAL,
        "name": visual_id,
        "position": {"x": x, "y": y, "z": z, "width": w, "height": h},
        "visual": {
            "visualType": "scatterChart",
            "query": {
                "queryState": {
                    "Category": {
                        "projections": [
                            {
                                "field": {
                                    "Column": {
                                        "Expression": {"SourceRef": {"Entity": "Fact_Risk_Register"}},
                                        "Property": "Risk_ID"
                                    }
                                },
                                "queryRef": "Fact_Risk_Register.Risk_ID"
                            }
                        ]
                    },
                    "Series": {
                        "projections": [
                            {
                                "field": {
                                    "Column": {
                                        "Expression": {"SourceRef": {"Entity": "Fact_Risk_Register"}},
                                        "Property": "Risk_Category"
                                    }
                                },
                                "queryRef": "Fact_Risk_Register.Risk_Category"
                            }
                        ]
                    },
                    "X": {
                        "projections": [
                            {
                                "field": {
                                    "Column": {
                                        "Expression": {"SourceRef": {"Entity": "Fact_Risk_Register"}},
                                        "Property": "Probability_Score"
                                    }
                                },
                                "queryRef": "Fact_Risk_Register.Probability_Score"
                            }
                        ]
                    },
                    "Y": {
                        "projections": [
                            {
                                "field": {
                                    "Column": {
                                        "Expression": {"SourceRef": {"Entity": "Fact_Risk_Register"}},
                                        "Property": "Cost_Impact_Expected"
                                    }
                                },
                                "queryRef": "Fact_Risk_Register.Cost_Impact_Expected"
                            }
                        ]
                    },
                    "Size": {
                        "projections": [
                            {
                                "field": {
                                    "Measure": {
                                        "Expression": {"SourceRef": {"Entity": "_Measures"}},
                                        "Property": "Total_EMV"
                                    }
                                },
                                "queryRef": "_Measures.Total_EMV"
                            }
                        ]
                    }
                }
            },
            "objects": {
                "categoryLabels": [{"properties": {"show": {"expr": {"Literal": {"Value": "true"}}}}}]
            }
        }
    }

def make_table(visual_id, x, y, w, h, z, columns_and_measures):
    projections = []
    for entity, prop, is_measure in columns_and_measures:
        if is_measure:
            projections.append({
                "field": {
                    "Measure": {
                        "Expression": {"SourceRef": {"Entity": entity}},
                        "Property": prop
                    }
                },
                "queryRef": f"{entity}.{prop}"
            })
        else:
            projections.append({
                "field": {
                    "Column": {
                        "Expression": {"SourceRef": {"Entity": entity}},
                        "Property": prop
                    }
                },
                "queryRef": f"{entity}.{prop}"
            })
            
    return {
        "$schema": SCHEMA_VISUAL,
        "name": visual_id,
        "position": {"x": x, "y": y, "z": z, "width": w, "height": h},
        "visual": {
            "visualType": "tableEx",
            "query": {
                "queryState": {
                    "Values": {
                        "projections": projections
                    }
                }
            }
        }
    }

def build_all_stakeholder_reports():
    base_dir = Path(__file__).resolve().parent.parent
    pages_base = base_dir / "PMO_Model.Report" / "definition" / "pages"
    
    # 0. Project Charter + 8 Main Stakeholder Pages + 1 Dashboard Pinning Page + 2 Drillthrough + 4 Tooltip Pages (16 pages total)
    all_pages = [
        ("Section_00_Project_Charter", "0. Project Charter & Governance", 1280, 720, None, False),
        ("Section_01_Project_Director", "1. Project Director / Executive", 1280, 720, None, False),
        ("Section_02_PMO_Controls", "2. PMO & Project Controls", 1280, 720, None, False),
        ("Section_03_Project_Manager", "3. Project Manager & Delivery", 1280, 720, None, False),
        ("Section_04_Site_Manager", "4. Site & Construction Execution", 1280, 720, None, False),
        ("Section_05_Cost_Controller", "5. Cost Controller & Forecasting", 1280, 720, None, False),
        ("Section_06_Subcontractor_CAM", "6. Subcontractors & CAMs", 1280, 720, None, False),
        ("Section_07_Risk_Manager", "7. Risk & Exposure Governance", 1280, 720, None, False),
        ("Section_08_Client_Owner", "8. Client & Owner Governance", 1280, 720, None, False),
        ("Section_09_Dashboard_Tiles", "9. Pin to Dashboard Hub & Alerts", 1280, 720, None, False),
        ("Drillthrough_CAM", "CAM Deep-Dive Drillthrough", 1280, 720, "Drillthrough", True),
        ("Drillthrough_WBS", "WBS Deep-Dive Drillthrough", 1280, 720, "Drillthrough", True),
        ("Tooltip_EVM", "EVM Tooltip", 320, 240, "Tooltip", True),
        ("Tooltip_Cost", "Cost & VOR Tooltip", 320, 240, "Tooltip", True),
        ("Tooltip_Risk", "Risk Tooltip", 320, 240, "Tooltip", True),
        ("Tooltip_WBS", "WBS Tooltip", 320, 240, "Tooltip", True)
    ]
    
    # Update pages.json
    pages_meta = {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.1.0/schema.json",
        "pageOrder": [name for name, _, _, _, _, _ in all_pages],
        "activePageName": "Section_00_Project_Charter"
    }
    with open(pages_base / "pages.json", "w", encoding="utf-8") as f:
        json.dump(pages_meta, f, indent=2)
        
    total_visuals = 0

    # --------------------------------------------------------------------------
    # 0. Project Charter & Governance Baseline (Page 0)
    # --------------------------------------------------------------------------
    p0 = write_page(pages_base, "Section_00_Project_Charter", "0. Project Charter & Governance")
    v_p0 = [
        make_header_textbox("tb_header_0", 20, 10, 1240, 48, 0, "0. Program Project Charter & Strategic Governance Baseline"),
        make_card("c_pc_pm", 20, 64, 210, 72, 1, "Project_Charter_Manager"),
        make_card("c_pc_spon", 235, 64, 245, 72, 2, "Project_Charter_Sponsor"),
        make_card("c_pc_time", 485, 64, 255, 72, 3, "Project_Charter_Timeline"),
        make_card("c_pc_bac", 745, 64, 165, 72, 4, "BAC"),
        make_card("c_pc_adjbac", 915, 64, 180, 72, 5, "Adjusted_BAC_with_VOR"),
        make_card("c_pc_eac", 1100, 64, 160, 72, 6, "EAC"),
        make_rich_textbox("tb_pc_biz_milestones", 20, 142, 610, 268, 10, [
            [("BUSINESS CASE, GOALS & MILESTONE SCHEDULE", "11pt", True, "#1E3A5F")],
            [("• Business Case: ", "9pt", True, "#2C3E50"), 
             ("Extend Skjold-class stealth MTB service life to 2035+ with modernized 3D Radar, Kongsberg CMS Link 16/22, NSM launchers, and NATO STANAG 4774 IAS cyber hardening (766M BAC vs 3.5B new-build cost).", "9pt", False, "#455A64")],
            [("• Key Goals: ", "9pt", True, "#2C3E50"), 
             ("Deliver on spec within 805.5M EAC envelope, verify >45 kt sprint speed, and complete Navy fleet handover by 2026-12-31.", "9pt", False, "#455A64")],
            [("CONTRACTUAL MILESTONE SCHEDULE TIMELINE", "10pt", True, "#1E3A5F")],
            [("• M01 (2025-01): ", "8.5pt", True, "#2E7D32"), ("Project Kickoff & Baseline Sign-Off [COMPLETED]", "8.5pt", False, "#455A64")],
            [("• M02 (2025-04): ", "8.5pt", True, "#2E7D32"), ("Naval Structural Architecture Freeze [COMPLETED]", "8.5pt", False, "#455A64")],
            [("• M03 (2025-07): ", "8.5pt", True, "#2E7D32"), ("FRP Carbon Sandwich Hull Vacuum Infusion [COMPLETED]", "8.5pt", False, "#455A64")],
            [("• M04 (2025-10): ", "8.5pt", True, "#2E7D32"), ("SES Lift Fans & Rubber Skirt Assembly [COMPLETED]", "8.5pt", False, "#455A64")],
            [("• M05 (2026-01): ", "8.5pt", True, "#2E7D32"), ("Main Gas Turbines & Titanium Silencer Lowering [COMPLETED]", "8.5pt", False, "#455A64")],
            [("• M06 (2026-03): ", "8.5pt", True, "#2E7D32"), ("3D AESA Radar Mast Erection & Hardware Mount [COMPLETED]", "8.5pt", False, "#455A64")],
            [("• M07 (2026-06): ", "8.5pt", True, "#C62828"), ("Active Status Date Demarcation [ACTIVE / CURRENT]", "8.5pt", False, "#455A64")],
            [("• M08 (2026-08): ", "8.5pt", True, "#F57C00"), ("Kongsberg CMS & IAS Cyber Accreditation [UPCOMING]", "8.5pt", False, "#455A64")],
            [("• M09 (2026-10): ", "8.5pt", True, "#F57C00"), ("Harbor Acceptance Trials (HAT) & Dock Tests [UPCOMING]", "8.5pt", False, "#455A64")],
            [("• M10 (2026-11): ", "8.5pt", True, "#F57C00"), ("Sea Acceptance Trials (SAT >45kt) in Skagerrak [UPCOMING]", "8.5pt", False, "#455A64")],
            [("• M11 (2026-12): ", "8.5pt", True, "#F57C00"), ("Final Commissioning & RNoN Fleet Handover [UPCOMING]", "8.5pt", False, "#455A64")]
        ]),
        make_table("tbl_pc_risks_issues", 640, 142, 620, 268, 11, [
            ("Fact_Risk_Register", "Risk_ID", False),
            ("Fact_Risk_Register", "Risk_Category", False),
            ("Fact_Risk_Register", "Risk_Description", False),
            ("Fact_Risk_Register", "Probability_Score", False),
            ("Fact_Risk_Register", "EMV", False),
            ("Fact_Risk_Register", "Schedule_Delay_Days", False),
            ("Fact_Risk_Register", "Risk_Status", False),
            ("Fact_Risk_Register", "Owner_CAM", False)
        ]),
        make_table("tbl_pc_scope_wbs", 20, 420, 610, 285, 20, [
            ("Dim_WBS", "WBS_L1", False),
            ("Dim_WBS", "CAM", False),
            ("_Measures", "BAC", True),
            ("_Measures", "EV_Cumulative", True),
            ("_Measures", "AC_Cumulative", True),
            ("_Measures", "Physical_Progress_%", True),
            ("_Measures", "CPI_RAG_Badge", True),
            ("_Measures", "SPI_RAG_Badge", True)
        ]),
        make_rich_textbox("tb_pc_team_dependencies", 640, 420, 620, 285, 21, [
            [("PROJECT LEADERSHIP TEAM & CONTROL ACCOUNT MANAGERS (CAM)", "11pt", True, "#1E3A5F")],
            [("• Frank Ellingsen: ", "9pt", True, "#2C3E50"), ("Project Manager & Lead Project Controller / PMO QA (WP-101)", "9pt", False, "#455A64")],
            [("• Torill Aas: ", "9pt", True, "#2C3E50"), ("Lead Naval Architect & Structural Engineering CAM (WP-102)", "9pt", False, "#455A64")],
            [("• Henrik Dale: ", "9pt", True, "#2C3E50"), ("Composite Hull, Bulkheads & Superstructure CAM (WP-201, 202, 203)", "9pt", False, "#455A64")],
            [("• Eirik Berg: ", "9pt", True, "#2C3E50"), ("Mechanical & SES Lift System CAM (WP-301, 302)", "9pt", False, "#455A64")],
            [("• Astrid Solberg: ", "9pt", True, "#2C3E50"), ("Propulsion, Gas Turbines & Waterjets CAM (WP-401, 402, 403)", "9pt", False, "#455A64")],
            [("• Martin Lie: ", "9pt", True, "#2C3E50"), ("Electrical & IAS Automation Cybersecurity CAM (WP-501, 502)", "9pt", False, "#455A64")],
            [("• Silje Moen: ", "9pt", True, "#2C3E50"), ("Combat Systems (CMS), 3D Radar & NSM Missiles CAM (WP-601, 602, 603)", "9pt", False, "#455A64")],
            [("• Tore Hansen: ", "9pt", True, "#2C3E50"), ("Outfitting, Auxiliary Systems, HAT & SAT Commissioning CAM (WP-701, 702, 801, 802)", "9pt", False, "#455A64")],
            [("• Steering Committee / Sponsor: ", "9pt", True, "#2C3E50"), ("Forsvarsmateriell (FMA) / Royal Norwegian Navy (RNoN)", "9pt", False, "#455A64")],
            [("CRITICAL PATH DEPENDENCIES & PARTNERS", "10pt", True, "#1E3A5F")],
            [("• Critical Path: ", "8.5pt", True, "#2C3E50"), ("Hull Infusion -> Gas Turbines -> CMS/Radar Mast -> IAS Cyber -> HAT/SAT Trials.", "8.5pt", False, "#455A64")],
            [("• Key Partners: ", "8.5pt", True, "#2C3E50"), ("Kongsberg Defence & Aerospace, Rolls-Royce OEM, NSM, SINTEF Ocean.", "8.5pt", False, "#455A64")]
        ])
    ]
    for v in v_p0:
        write_visual(p0, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 1. Project Director / Executive
    # --------------------------------------------------------------------------
    p1 = write_page(pages_base, "Section_01_Project_Director", "1. Project Director / Executive")
    v_p1 = [
        make_header_textbox("tb_header_1", 20, 10, 1240, 48, 0, "1. Project Director & Executive Overview"),
        make_card("c_cpi", 20, 64, 130, 72, 1, "CPI_RAG_Badge"),
        make_card("c_spi", 160, 64, 130, 72, 2, "SPI_RAG_Badge"),
        make_card("c_phys", 300, 64, 140, 72, 3, "Physical_Progress_%"),
        make_card("c_cv", 450, 64, 150, 72, 4, "CV_Data_Label"),
        make_card("c_sv", 610, 64, 150, 72, 5, "SV_Data_Label"),
        make_card("c_eac", 770, 64, 150, 72, 6, "EAC"),
        make_card("c_vac", 930, 64, 150, 72, 7, "VAC_RAG_Badge"),
        make_card("c_exp", 1090, 64, 170, 72, 8, "Total_Contract_Exposure"),
        make_line_chart_with_variances("ch_scurve", 20, 145, 680, 295, 10, "Dim_Date", "Year_Month", ["PV_Cumulative", "EV_Cumulative", "AC_Cumulative"]),
        make_line_chart_with_variances("ch_indices", 710, 145, 550, 295, 11, "Dim_Date", "Year_Month", ["CPI", "SPI"]),
        make_table("tbl_exec_sum", 20, 450, 1240, 255, 20, [
            ("Dim_WBS", "WBS_Code", False),
            ("Dim_WBS", "WBS_L1", False),
            ("Dim_WBS", "CAM", False),
            ("_Measures", "BAC", True),
            ("_Measures", "EV_Cumulative", True),
            ("_Measures", "AC_Cumulative", True),
            ("_Measures", "Physical_Progress_%", True),
            ("_Measures", "CPI_RAG_Badge", True),
            ("_Measures", "SPI_RAG_Badge", True),
            ("_Measures", "CV_Data_Label", True),
            ("_Measures", "SV_Data_Label", True),
            ("_Measures", "EAC", True),
            ("_Measures", "VAC_RAG_Badge", True)
        ])
    ]
    for v in v_p1:
        write_visual(p1, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 2. PMO & Project Controls (With Cumulative Variance Trend Line Chart)
    # --------------------------------------------------------------------------
    p2 = write_page(pages_base, "Section_02_PMO_Controls", "2. PMO & Project Controls")
    v_p2 = [
        make_header_textbox("tb_header_2", 20, 10, 1240, 48, 0, "2. PMO & Project Controls EVM Deep-Dive"),
        make_card("c_pv2", 20, 64, 160, 72, 1, "PV_Cumulative"),
        make_card("c_ev2", 190, 64, 160, 72, 2, "EV_Cumulative"),
        make_card("c_ac2", 360, 64, 160, 72, 3, "AC_Cumulative"),
        make_card("c_cv2", 530, 64, 160, 72, 4, "CV_Data_Label"),
        make_card("c_sv2", 700, 64, 160, 72, 5, "SV_Data_Label"),
        make_card("c_tcpi_bac", 870, 64, 190, 72, 6, "TCPI_BAC"),
        make_card("c_tcpi_eac", 1070, 64, 190, 72, 7, "TCPI_EAC"),
        make_line_chart_with_variances("ch_scurve_2", 20, 145, 680, 295, 10, "Dim_Date", "Year_Month", ["PV_Cumulative", "EV_Cumulative", "AC_Cumulative"]),
        make_line_chart_with_variances("ch_variance_trends", 710, 145, 550, 295, 11, "Dim_Date", "Year_Month", ["CV", "SV"]),
        make_table("tbl_pmo_evm", 20, 450, 1240, 255, 20, [
            ("Dim_WBS", "Task_ID", False),
            ("Dim_WBS", "Task_Name", False),
            ("Dim_WBS", "CAM", False),
            ("_Measures", "BAC", True),
            ("_Measures", "PV_Cumulative", True),
            ("_Measures", "EV_Cumulative", True),
            ("_Measures", "AC_Cumulative", True),
            ("_Measures", "CV_Data_Label", True),
            ("_Measures", "SV_Data_Label", True),
            ("_Measures", "CPI_RAG_Badge", True),
            ("_Measures", "SPI_RAG_Badge", True),
            ("_Measures", "EAC", True)
        ])
    ]
    for v in v_p2:
        write_visual(p2, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 3. Project Manager & Delivery
    # --------------------------------------------------------------------------
    p3 = write_page(pages_base, "Section_03_Project_Manager", "3. Project Manager & Delivery")
    v_p3 = [
        make_header_textbox("tb_header_3", 20, 10, 1240, 48, 0, "3. Project Manager & Construction Gantt Delivery"),
        make_card("c_plan3", 20, 64, 230, 72, 1, "Planned_%"),
        make_card("c_phys3", 260, 64, 240, 72, 2, "Physical_Progress_%"),
        make_card("c_spi3", 510, 64, 240, 72, 3, "SPI_RAG_Badge"),
        make_card("c_sv3", 760, 64, 240, 72, 4, "SV_Data_Label"),
        make_card("c_slip3", 1010, 64, 250, 72, 5, "Total_Schedule_Slippage_Days"),
        make_line_chart_with_variances("ch_scurve_3", 20, 145, 680, 295, 10, "Dim_Date", "Year_Month", ["PV_Cumulative", "EV_Cumulative"]),
        make_line_chart_with_variances("ch_sv_trend_3", 710, 145, 550, 295, 11, "Dim_Date", "Year_Month", ["SV"]),
        make_table("tbl_gantt_3", 20, 450, 1240, 255, 20, [
            ("Dim_WBS", "Task_ID", False),
            ("Dim_WBS", "WBS_Code", False),
            ("Dim_WBS", "Task_Name", False),
            ("Dim_WBS", "CAM", False),
            ("_Measures", "WP_Planned_Start_Period", True),
            ("_Measures", "WP_Planned_Finish_Period", True),
            ("_Measures", "WP_Planned_Duration_Months", True),
            ("_Measures", "BAC", True),
            ("_Measures", "EV_Cumulative", True),
            ("_Measures", "Physical_Progress_%", True),
            ("_Measures", "SPI_RAG_Badge", True),
            ("_Measures", "SV_Data_Label", True)
        ])
    ]
    for v in v_p3:
        write_visual(p3, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 4. Site & Construction Execution
    # --------------------------------------------------------------------------
    p4 = write_page(pages_base, "Section_04_Site_Manager", "4. Site & Construction Execution")
    v_p4 = [
        make_header_textbox("tb_header_4", 20, 10, 1240, 48, 0, "4. Site & Field Execution Progress"),
        make_card("c_ev4", 20, 64, 230, 72, 1, "EV_Cumulative"),
        make_card("c_ac4", 260, 64, 240, 72, 2, "AC_Cumulative"),
        make_card("c_phys4", 510, 64, 240, 72, 3, "Physical_Progress_%"),
        make_card("c_cv4", 760, 64, 240, 72, 4, "CV_Periodic_Data_Label"),
        make_card("c_sv4", 1010, 64, 250, 72, 5, "SV_Periodic_Data_Label"),
        make_line_chart_with_variances("ch_spend_line_4", 20, 145, 620, 285, 10, "Dim_Date", "Year_Month", ["EV", "AC"]),
        make_column_chart("ch_wbs_prog_4", 650, 145, 610, 285, 11, "Dim_WBS", "WBS_L1", ["EV_Cumulative"]),
        make_table("tbl_site_4", 20, 445, 1240, 260, 20, [
            ("Dim_WBS", "Task_ID", False),
            ("Dim_WBS", "Task_Name", False),
            ("Dim_WBS", "CAM", False),
            ("Dim_WBS", "WBS_L1", False),
            ("_Measures", "BAC", True),
            ("_Measures", "EV_Cumulative", True),
            ("_Measures", "AC_Cumulative", True),
            ("_Measures", "Physical_Progress_%", True),
            ("_Measures", "CPI_RAG_Badge", True),
            ("_Measures", "SPI_RAG_Badge", True)
        ])
    ]
    for v in v_p4:
        write_visual(p4, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 5. Cost Controller & Forecasting
    # --------------------------------------------------------------------------
    p5 = write_page(pages_base, "Section_05_Cost_Controller", "5. Cost Controller & Forecasting")
    v_p5 = [
        make_header_textbox("tb_header_5", 20, 10, 1240, 48, 0, "5. Cost Controller & Budget Forecasting"),
        make_card("c_bac5", 20, 64, 160, 72, 1, "BAC"),
        make_card("c_vor5", 190, 64, 190, 72, 2, "VOR_Total_Approved_Cost"),
        make_card("c_adj5", 390, 64, 210, 72, 3, "Adjusted_BAC_with_VOR"),
        make_card("c_eac5", 610, 64, 210, 72, 4, "EAC"),
        make_card("c_vac5", 830, 64, 210, 72, 5, "VAC_RAG_Badge"),
        make_card("c_delta5", 1050, 64, 210, 72, 6, "EAC_vs_BAC_Variance"),
        make_column_chart("ch_cost_waterfall", 20, 145, 620, 285, 10, "Dim_WBS", "WBS_L1", ["BAC", "AC_Cumulative", "EAC"]),
        make_column_chart("ch_vor_types_5", 650, 145, 610, 285, 11, "Fact_Change_Request_VOR", "VOR_Type", ["VOR_Total_Approved_Cost"]),
        make_table("tbl_cost_ctrl_5", 20, 445, 1240, 260, 20, [
            ("Fact_Change_Request_VOR", "VOR_ID", False),
            ("Fact_Change_Request_VOR", "Task_ID", False),
            ("Fact_Change_Request_VOR", "VOR_Title", False),
            ("Fact_Change_Request_VOR", "VOR_Type", False),
            ("Fact_Change_Request_VOR", "Status", False),
            ("Fact_Change_Request_VOR", "Cost_Impact_Claimed", False),
            ("Fact_Change_Request_VOR", "Cost_Impact_Approved", False),
            ("Fact_Change_Request_VOR", "Schedule_Impact_Days", False),
            ("Fact_Change_Request_VOR", "Approved_Date", False)
        ])
    ]
    for v in v_p5:
        write_visual(p5, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 6. Subcontractor & CAM Performance
    # --------------------------------------------------------------------------
    p6 = write_page(pages_base, "Section_06_Subcontractor_CAM", "6. Subcontractors & CAMs")
    v_p6 = [
        make_header_textbox("tb_header_6", 20, 10, 1240, 48, 0, "6. Subcontractor & CAM Control Account Performance"),
        make_card("c_bac6", 20, 64, 190, 72, 1, "BAC"),
        make_card("c_ev6", 220, 64, 200, 72, 2, "EV_Cumulative"),
        make_card("c_ac6", 430, 64, 200, 72, 3, "AC_Cumulative"),
        make_card("c_cpi6", 640, 64, 200, 72, 4, "CPI_RAG_Badge"),
        make_card("c_spi6", 850, 64, 200, 72, 5, "SPI_RAG_Badge"),
        make_card("c_risks6", 1060, 64, 200, 72, 6, "Active_Risks_Count"),
        make_column_chart("ch_cam_cpi", 20, 145, 620, 285, 10, "Dim_WBS", "CAM", ["EV_Cumulative", "AC_Cumulative"]),
        make_column_chart("ch_cam_spi", 650, 145, 610, 285, 11, "Dim_WBS", "CAM", ["BAC", "EAC"]),
        make_table("tbl_cam_matrix_6", 20, 445, 1240, 260, 20, [
            ("Dim_WBS", "CAM", False),
            ("Dim_WBS", "WBS_L1", False),
            ("_Measures", "BAC", True),
            ("_Measures", "EV_Cumulative", True),
            ("_Measures", "AC_Cumulative", True),
            ("_Measures", "Physical_Progress_%", True),
            ("_Measures", "CPI_RAG_Badge", True),
            ("_Measures", "SPI_RAG_Badge", True),
            ("_Measures", "CV_Data_Label", True),
            ("_Measures", "SV_Data_Label", True),
            ("_Measures", "EAC", True)
        ])
    ]
    for v in v_p6:
        write_visual(p6, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 7. Risk & Exposure Governance
    # --------------------------------------------------------------------------
    p7 = write_page(pages_base, "Section_07_Risk_Manager", "7. Risk & Exposure Governance")
    v_p7 = [
        make_header_textbox("tb_header_7", 20, 10, 1240, 48, 0, "7. Risk Manager & 5x5 Exposure Matrix"),
        make_card("c_rcnt7", 20, 64, 230, 72, 1, "Active_Risks_Count"),
        make_card("c_remv7", 260, 64, 240, 72, 2, "Active_Risk_EMV"),
        make_card("c_rtot7", 510, 64, 240, 72, 3, "Total_EMV"),
        make_card("c_rdel7", 760, 64, 240, 72, 4, "Max_Risk_Schedule_Delay_Days"),
        make_card("c_rwgt7", 1010, 64, 250, 72, 5, "Risk_Exposure_RAG_Badge"),
        make_scatter_risk_matrix("ch_risk_mat_7", 20, 145, 620, 285, 10),
        make_column_chart("ch_rdel_7", 650, 145, 610, 285, 11, "Fact_Risk_Register", "Risk_ID", ["Max_Risk_Schedule_Delay_Days"]),
        make_table("tbl_risk_log_7", 20, 445, 1240, 260, 20, [
            ("Fact_Risk_Register", "Risk_ID", False),
            ("Fact_Risk_Register", "Task_ID", False),
            ("Fact_Risk_Register", "Risk_Category", False),
            ("Fact_Risk_Register", "Risk_Description", False),
            ("Fact_Risk_Register", "Probability_Score", False),
            ("Fact_Risk_Register", "Cost_Impact_Expected", False),
            ("Fact_Risk_Register", "EMV", False),
            ("Fact_Risk_Register", "Schedule_Delay_Days", False),
            ("Fact_Risk_Register", "Risk_Status", False),
            ("Fact_Risk_Register", "Owner_CAM", False)
        ])
    ]
    for v in v_p7:
        write_visual(p7, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 8. Client & Owner Governance
    # --------------------------------------------------------------------------
    p8 = write_page(pages_base, "Section_08_Client_Owner", "8. Client & Owner Governance")
    v_p8 = [
        make_header_textbox("tb_header_8", 20, 10, 1240, 48, 0, "8. Client & Owner Status Governance"),
        make_card("c_bac8", 20, 64, 180, 72, 1, "BAC"),
        make_card("c_adj8", 210, 64, 200, 72, 2, "Adjusted_BAC_with_VOR"),
        make_card("c_phys8", 420, 64, 200, 72, 3, "Physical_Progress_%"),
        make_card("c_health8", 630, 64, 200, 72, 4, "Project_Health_Badge"),
        make_card("c_exp8", 840, 64, 230, 72, 5, "Total_Contract_Exposure"),
        make_card("c_date8", 1080, 64, 180, 72, 6, "Data_Date_Label"),
        make_line_chart_with_variances("ch_client_scurve", 20, 145, 680, 295, 10, "Dim_Date", "Year_Month", ["PV_Cumulative", "EV_Cumulative"]),
        make_column_chart("ch_client_vor", 710, 145, 550, 295, 11, "Fact_Change_Request_VOR", "VOR_Type", ["VOR_Total_Approved_Cost"]),
        make_table("tbl_client_milestones", 20, 450, 1240, 255, 20, [
            ("Dim_WBS", "WBS_Code", False),
            ("Dim_WBS", "WBS_L1", False),
            ("Dim_WBS", "Task_Name", False),
            ("_Measures", "BAC", True),
            ("_Measures", "Adjusted_BAC_with_VOR", True),
            ("_Measures", "EV_Cumulative", True),
            ("_Measures", "Physical_Progress_%", True),
            ("_Measures", "Project_Health_Badge", True)
        ])
    ]
    for v in v_p8:
        write_visual(p8, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 9. Power BI Service Dashboard Pinning Hub & Alert Visuals (Page 9)
    # --------------------------------------------------------------------------
    p_dash = write_page(pages_base, "Section_09_Dashboard_Tiles", "9. Pin to Dashboard Hub & Alerts")
    v_pdash = [
        make_header_textbox("tb_dash_hdr", 20, 10, 1240, 48, 0, "9. Power BI Service Executive Dashboard Hub & Alert Trigger Visuals"),
        make_card("c_tile_cpi", 20, 64, 190, 76, 1, "CPI"),
        make_card("c_tile_spi", 220, 64, 190, 76, 2, "SPI"),
        make_card("c_tile_eac", 420, 64, 200, 76, 3, "EAC"),
        make_card("c_tile_vac", 630, 64, 200, 76, 4, "VAC"),
        make_card("c_tile_risk_emv", 840, 64, 200, 76, 5, "Active_Risk_EMV"),
        make_card("c_tile_tcpi", 1050, 64, 210, 76, 6, "TCPI_EAC"),
        make_line_chart_with_variances("ch_tile_scurve", 20, 148, 610, 265, 10, "Dim_Date", "Year_Month", ["PV_Cumulative", "EV_Cumulative", "AC_Cumulative"]),
        make_column_chart("ch_tile_wbs_perf", 640, 148, 620, 265, 11, "Dim_WBS", "WBS_L1", ["EV", "AC"], add_status_line=False),
        make_table("tbl_tile_exec_matrix", 20, 422, 610, 285, 20, [
            ("Dim_WBS", "WBS_L1", False),
            ("Dim_WBS", "CAM", False),
            ("_Measures", "BAC", True),
            ("_Measures", "EV_Cumulative", True),
            ("_Measures", "CPI_RAG_Badge", True),
            ("_Measures", "SPI_RAG_Badge", True),
            ("_Measures", "Physical_Progress_%", True)
        ]),
        make_table("tbl_tile_risk_alerts", 640, 422, 620, 285, 21, [
            ("Fact_Risk_Register", "Risk_ID", False),
            ("Fact_Risk_Register", "Risk_Category", False),
            ("Fact_Risk_Register", "EMV", False),
            ("Fact_Risk_Register", "Schedule_Delay_Days", False),
            ("Fact_Risk_Register", "Risk_Status", False),
            ("Fact_Risk_Register", "Owner_CAM", False)
        ])
    ]
    for v in v_pdash:
        write_visual(p_dash, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 10. CAM Deep-Dive Drillthrough Page (1280x720)
    # --------------------------------------------------------------------------
    p9 = write_page(pages_base, "Drillthrough_CAM", "CAM Deep-Dive Drillthrough", 1280, 720, page_type="Drillthrough", is_hidden=True)
    v_p9 = [
        make_header_textbox("tb_dt_hdr", 20, 10, 1240, 48, 0, "Control Account Manager (CAM) Drillthrough Deep-Dive"),
        make_card("c_dt_bac", 20, 64, 190, 72, 1, "BAC"),
        make_card("c_dt_ev", 220, 64, 200, 72, 2, "EV_Cumulative"),
        make_card("c_dt_ac", 430, 64, 200, 72, 3, "AC_Cumulative"),
        make_card("c_dt_cpi", 640, 64, 200, 72, 4, "CPI_RAG_Badge"),
        make_card("c_dt_spi", 850, 64, 200, 72, 5, "SPI_RAG_Badge"),
        make_card("c_dt_eac", 1060, 64, 200, 72, 6, "EAC"),
        make_line_chart_with_variances("ch_dt_scurve", 20, 145, 680, 295, 10, "Dim_Date", "Year_Month", ["PV_Cumulative", "EV_Cumulative", "AC_Cumulative"]),
        make_column_chart("ch_dt_vars", 710, 145, 550, 295, 11, "Dim_Date", "Year_Month", ["CV_Periodic", "SV_Periodic"], add_status_line=True),
        make_table("tbl_dt_tasks", 20, 450, 1240, 255, 20, [
            ("Dim_WBS", "Task_ID", False),
            ("Dim_WBS", "WBS_Code", False),
            ("Dim_WBS", "Task_Name", False),
            ("_Measures", "BAC", True),
            ("_Measures", "EV_Cumulative", True),
            ("_Measures", "AC_Cumulative", True),
            ("_Measures", "Physical_Progress_%", True),
            ("_Measures", "CPI_RAG_Badge", True),
            ("_Measures", "SPI_RAG_Badge", True),
            ("_Measures", "CV_Data_Label", True),
            ("_Measures", "SV_Data_Label", True),
            ("_Measures", "EAC", True),
            ("_Measures", "VAC_RAG_Badge", True)
        ])
    ]
    for v in v_p9:
        write_visual(p9, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 10. WBS Work Package Drillthrough Page (1280x720)
    # --------------------------------------------------------------------------
    p10 = write_page(pages_base, "Drillthrough_WBS", "WBS Deep-Dive Drillthrough", 1280, 720, page_type="Drillthrough", is_hidden=True)
    v_p10 = [
        make_header_textbox("tb_dt_wbs_hdr", 20, 10, 1240, 48, 0, "WBS Work Package Deep-Dive & S-Curve Drillthrough"),
        make_card("c_dtw_bac", 20, 64, 190, 72, 1, "BAC"),
        make_card("c_dtw_ev", 220, 64, 200, 72, 2, "EV_Cumulative"),
        make_card("c_dtw_ac", 430, 64, 200, 72, 3, "AC_Cumulative"),
        make_card("c_dtw_phys", 640, 64, 200, 72, 4, "Physical_Progress_%"),
        make_card("c_dtw_cv", 850, 64, 200, 72, 5, "CV_Data_Label"),
        make_card("c_dtw_sv", 1060, 64, 200, 72, 6, "SV_Data_Label"),
        make_line_chart_with_variances("ch_dtw_scurve", 20, 145, 680, 295, 10, "Dim_Date", "Year_Month", ["PV_Cumulative", "EV_Cumulative", "AC_Cumulative"]),
        make_column_chart("ch_dtw_cost_ev", 710, 145, 550, 295, 11, "Dim_Date", "Year_Month", ["EV", "AC"], add_status_line=True),
        make_table("tbl_dtw_details", 20, 450, 1240, 255, 20, [
            ("Dim_WBS", "Task_ID", False),
            ("Dim_WBS", "WBS_Code", False),
            ("Dim_WBS", "Task_Name", False),
            ("Dim_WBS", "CAM", False),
            ("_Measures", "BAC", True),
            ("_Measures", "EV_Cumulative", True),
            ("_Measures", "AC_Cumulative", True),
            ("_Measures", "CPI_RAG_Badge", True),
            ("_Measures", "SPI_RAG_Badge", True),
            ("_Measures", "EAC", True)
        ])
    ]
    for v in v_p10:
        write_visual(p10, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 11. EVM Contextual Tooltip Page (320x240)
    # --------------------------------------------------------------------------
    p11 = write_page(pages_base, "Tooltip_EVM", "EVM Tooltip", 320, 240, page_type="Tooltip", is_hidden=True)
    v_p11 = [
        make_textbox("tb_tt_title", 10, 10, 300, 30, 0, "EVM Period Snapshot", font_size="10pt"),
        make_card("c_tt_health", 10, 45, 300, 50, 1, "EVM_Status_Summary"),
        make_table("tbl_tt_metrics", 10, 100, 300, 130, 2, [
            ("_Measures", "EV_Cumulative", True),
            ("_Measures", "PV_Cumulative", True),
            ("_Measures", "AC_Cumulative", True),
            ("_Measures", "CPI_RAG_Badge", True),
            ("_Measures", "SPI_RAG_Badge", True),
            ("_Measures", "CV_Data_Label", True),
            ("_Measures", "SV_Data_Label", True)
        ])
    ]
    for v in v_p11:
        write_visual(p11, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 12. Cost & VOR Tooltip Page (320x240)
    # --------------------------------------------------------------------------
    p12 = write_page(pages_base, "Tooltip_Cost", "Cost & VOR Tooltip", 320, 240, page_type="Tooltip", is_hidden=True)
    v_p12 = [
        make_textbox("tb_ttc_title", 10, 10, 300, 30, 0, "Cost & VOR Snapshot", font_size="10pt"),
        make_card("c_ttc_eac", 10, 45, 300, 50, 1, "EAC"),
        make_table("tbl_ttc_metrics", 10, 100, 300, 130, 2, [
            ("_Measures", "BAC", True),
            ("_Measures", "VOR_Total_Approved_Cost", True),
            ("_Measures", "Adjusted_BAC_with_VOR", True),
            ("_Measures", "AC_Cumulative", True),
            ("_Measures", "EAC_vs_BAC_Variance", True)
        ])
    ]
    for v in v_p12:
        write_visual(p12, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 13. Risk Tooltip Page (320x240)
    # --------------------------------------------------------------------------
    p13 = write_page(pages_base, "Tooltip_Risk", "Risk Tooltip", 320, 240, page_type="Tooltip", is_hidden=True)
    v_p13 = [
        make_textbox("tb_ttr_title", 10, 10, 300, 30, 0, "Risk Exposure Snapshot", font_size="10pt"),
        make_card("c_ttr_emv", 10, 45, 300, 50, 1, "Total_EMV"),
        make_table("tbl_ttr_metrics", 10, 100, 300, 130, 2, [
            ("_Measures", "Active_Risks_Count", True),
            ("_Measures", "Active_Risk_EMV", True),
            ("_Measures", "Max_Risk_Schedule_Delay_Days", True),
            ("_Measures", "Risk_Exposure_RAG_Badge", True)
        ])
    ]
    for v in v_p13:
        write_visual(p13, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 14. WBS Tooltip Page (320x240)
    # --------------------------------------------------------------------------
    p14 = write_page(pages_base, "Tooltip_WBS", "WBS Tooltip", 320, 240, page_type="Tooltip", is_hidden=True)
    v_p14 = [
        make_textbox("tb_ttw_title", 10, 10, 300, 30, 0, "WBS Delivery Snapshot", font_size="10pt"),
        make_card("c_ttw_phys", 10, 45, 300, 50, 1, "Physical_Progress_%"),
        make_table("tbl_ttw_metrics", 10, 100, 300, 130, 2, [
            ("_Measures", "BAC", True),
            ("_Measures", "EV_Cumulative", True),
            ("_Measures", "AC_Cumulative", True),
            ("_Measures", "SPI_RAG_Badge", True),
            ("_Measures", "SV_Data_Label", True)
        ])
    ]
    for v in v_p14:
        write_visual(p14, v["name"], v)
        total_visuals += 1

    print(f"[SUCCESS] Built Section_00_Project_Charter + 8 Stakeholder Dashboards + 2 Drillthroughs + 4 Tooltips ({total_visuals} total PBIR visuals).")

if __name__ == "__main__":
    build_all_stakeholder_reports()

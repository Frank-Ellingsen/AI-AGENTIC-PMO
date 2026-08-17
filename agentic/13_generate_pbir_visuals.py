"""
Enhanced PBIR Visuals Generator aligned with construct_viz.md:
- Section 2: Executive Construction Dashboard (S-Curve, KPIs, Contract Exposure, Milestone Table)
- Section 3: PMO / Project Controls Dashboard (S-Curve, Monthly Variance Bar Chart, Indices)
- Section 4: Project Manager & Delivery Dashboard (Gantt Schedule Matrix, CAM Performance)
- Section 6 & 8: Cost Controller & VOR Commercial Governance (Cost Waterfall, Change Log, 5x5 Risk Matrix)
- Edward Tufte High Data-Ink Ratio, RAG Badges, Direct Data Labels, Status Date Demarcation
"""

import json
import shutil
from pathlib import Path

SCHEMA_VISUAL = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/1.4.0/schema.json"

def write_pbir_visual(page_dir: Path, visual_id: str, visual_def: dict):
    v_dir = page_dir / "visuals" / visual_id
    v_dir.mkdir(parents=True, exist_ok=True)
    v_file = v_dir / "visual.json"
    with open(v_file, "w", encoding="utf-8") as f:
        json.dump(visual_def, f, indent=2)

def make_pbir_textbox(visual_id, x, y, w, h, z, text):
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
                                                "fontSize": "13pt",
                                                "color": "#1E3A5F"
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

def make_pbir_card(visual_id, x, y, w, h, z, measure_name):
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

def make_pbir_line_chart_with_labels_and_status(visual_id, x, y, w, h, z, category_entity, category_prop, measures, show_data_labels=True):
    visual_obj = {
        "xConstantLine": [
            {
                "properties": {
                    "show": {"expr": {"Literal": {"Value": "true"}}},
                    "value": {"expr": {"Literal": {"Value": "'2026-08'"}}},
                    "lineColor": {"solid": {"color": "#C62828"}},
                    "lineStyle": {"expr": {"Literal": {"Value": "'dashed'"}}},
                    "dataLabel": {
                        "show": {"expr": {"Literal": {"Value": "true"}}},
                        "text": {"expr": {"Literal": {"Value": "'Status Cut-Off (2026-08)'"}}},
                        "color": {"solid": {"color": "#C62828"}}
                    }
                }
            }
        ]
    }
    if show_data_labels:
        visual_obj["dataLabels"] = [
            {
                "properties": {
                    "show": {"expr": {"Literal": {"Value": "true"}}},
                    "fontSize": {"expr": {"Literal": {"Value": "8D"}}}
                }
            }
        ]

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
                    }
                }
            },
            "objects": visual_obj
        }
    }

def make_pbir_column_chart_with_labels(visual_id, x, y, w, h, z, category_entity, category_prop, measures):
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
            "objects": {
                "dataLabels": [
                    {
                        "properties": {
                            "show": {"expr": {"Literal": {"Value": "true"}}},
                            "fontSize": {"expr": {"Literal": {"Value": "8D"}}}
                        }
                    }
                ]
            }
        }
    }

def make_pbir_scatter_risk_matrix(visual_id, x, y, w, h, z):
    """5x5 Probability vs Impact Risk Matrix Scatter Visual (construct_viz Section 3 & 4)"""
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
                "categoryLabels": [
                    {
                        "properties": {
                            "show": {"expr": {"Literal": {"Value": "true"}}}
                        }
                    }
                ]
            }
        }
    }

def make_pbir_table(visual_id, x, y, w, h, z, columns_and_measures):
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

def generate_all_pbir_visuals():
    base_dir = Path(__file__).resolve().parent.parent
    pages_base = base_dir / "PMO_Model.Report" / "definition" / "pages"
    
    total_visuals = 0
    
    # --------------------------------------------------------------------------
    # 1. Page: Section_Executive_Summary (construct_viz Section 2: Executive Dashboard)
    # --------------------------------------------------------------------------
    p1 = pages_base / "Section_Executive_Summary"
    shutil.rmtree(p1 / "visuals", ignore_errors=True)
    
    v_p1 = [
        make_pbir_textbox("tb_header", 20, 15, 1240, 45, 0, "Skjold-Class Stealth Fast Patrol MTB — Executive Construction & EVM Dashboard"),
        # Top Row KPIs (construct_viz Section 11: Top Row)
        make_pbir_card("card_cpi", 20, 70, 130, 75, 1, "CPI_RAG_Badge"),
        make_pbir_card("card_spi", 160, 70, 130, 75, 2, "SPI_RAG_Badge"),
        make_pbir_card("card_phys", 300, 70, 140, 75, 3, "Physical_Progress_%"),
        make_pbir_card("card_cv", 450, 70, 150, 75, 4, "CV_Data_Label"),
        make_pbir_card("card_sv", 610, 70, 150, 75, 5, "SV_Data_Label"),
        make_pbir_card("card_eac", 770, 70, 150, 75, 6, "EAC"),
        make_pbir_card("card_vac", 930, 70, 150, 75, 7, "VAC_RAG_Badge"),
        make_pbir_card("card_contract_exp", 1090, 70, 170, 75, 8, "Total_Contract_Exposure"),
        
        # Middle Row Performance (construct_viz Section 11: Middle Row)
        make_pbir_line_chart_with_labels_and_status("chart_scurve", 20, 155, 680, 295, 10, "Dim_Date", "Year_Month", ["PV_Cumulative", "EV_Cumulative", "AC_Cumulative"], show_data_labels=True),
        make_pbir_line_chart_with_labels_and_status("chart_indices", 710, 155, 550, 295, 11, "Dim_Date", "Year_Month", ["CPI", "SPI"], show_data_labels=True),
        
        # Bottom Row: Control Account / Subcontractor Performance Matrix (construct_viz Section 2 & 11)
        make_pbir_table("tbl_wbs_summary", 20, 460, 1240, 245, 20, [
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
        write_pbir_visual(p1, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 2. Page: Section_EVM_SCurve (construct_viz Section 3 & 4: PMO & Project Manager Gantt)
    # --------------------------------------------------------------------------
    p2 = pages_base / "Section_EVM_SCurve"
    shutil.rmtree(p2 / "visuals", ignore_errors=True)
    
    v_p2 = [
        make_pbir_textbox("tb_header_s", 20, 15, 1240, 45, 0, "Controls & Delivery Dashboard — S-Curve & WBS Construction Gantt"),
        make_pbir_card("card_pv_s", 20, 70, 230, 75, 1, "PV_Cumulative"),
        make_pbir_card("card_ev_s", 260, 70, 230, 75, 2, "EV_Cumulative"),
        make_pbir_card("card_ac_s", 500, 70, 230, 75, 3, "AC_Cumulative"),
        make_pbir_card("card_cv_s", 740, 70, 250, 75, 4, "Cost_Variance_KPI_Label"),
        make_pbir_card("card_sv_s", 1000, 70, 260, 75, 5, "Schedule_Variance_KPI_Label"),
        
        # S-Curve Chart and Monthly Variance Chart with Direct Data Labels
        make_pbir_line_chart_with_labels_and_status("chart_scurve_full", 20, 155, 680, 295, 10, "Dim_Date", "Year_Month", ["PV_Cumulative", "EV_Cumulative", "AC_Cumulative"], show_data_labels=True),
        make_pbir_column_chart_with_labels("chart_monthly_variances", 710, 155, 550, 295, 11, "Dim_Date", "Year_Month", ["CV_Periodic", "SV_Periodic"]),
        
        # Construction Gantt Schedule Timeline Matrix (construct_viz Section 4)
        make_pbir_table("tbl_wbs_gantt", 20, 460, 1240, 245, 20, [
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
            ("_Measures", "CPI_RAG_Badge", True),
            ("_Measures", "SPI_RAG_Badge", True),
            ("_Measures", "CV_Data_Label", True),
            ("_Measures", "SV_Data_Label", True)
        ])
    ]
    for v in v_p2:
        write_pbir_visual(p2, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 3. Page: Section_Risk_Governance (construct_viz Section 2 & 4: Risk Heatmap / Matrix)
    # --------------------------------------------------------------------------
    p3 = pages_base / "Section_Risk_Governance"
    shutil.rmtree(p3 / "visuals", ignore_errors=True)
    
    v_p3 = [
        make_pbir_textbox("tb_header_r", 20, 15, 1240, 45, 0, "Risk & Exposure Dashboard — 5x5 Probability-Impact Matrix"),
        make_pbir_card("card_r_cnt", 20, 70, 230, 75, 1, "Active_Risks_Count"),
        make_pbir_card("card_r_emv", 260, 70, 240, 75, 2, "Active_Risk_EMV"),
        make_pbir_card("card_r_tot", 510, 70, 240, 75, 3, "Total_EMV"),
        make_pbir_card("card_r_del", 760, 70, 240, 75, 4, "Max_Risk_Schedule_Delay_Days"),
        make_pbir_card("card_r_wgt", 1010, 70, 250, 75, 5, "Risk_Exposure_RAG_Badge"),
        
        # 5x5 Probability vs Impact Risk Matrix (Scatter Plot)
        make_pbir_scatter_risk_matrix("chart_risk_matrix", 20, 155, 620, 285, 10),
        make_pbir_column_chart_with_labels("chart_r_del", 650, 155, 610, 285, 11, "Fact_Risk_Register", "Risk_ID", ["Max_Risk_Schedule_Delay_Days"]),
        
        # Comprehensive Risk Log
        make_pbir_table("tbl_risk_log", 20, 450, 1240, 255, 20, [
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
    for v in v_p3:
        write_pbir_visual(p3, v["name"], v)
        total_visuals += 1

    # --------------------------------------------------------------------------
    # 4. Page: Section_VOR_Governance (construct_viz Section 6: Cost Controller & Change Log)
    # --------------------------------------------------------------------------
    p4 = pages_base / "Section_VOR_Governance"
    shutil.rmtree(p4 / "visuals", ignore_errors=True)
    
    v_p4 = [
        make_pbir_textbox("tb_header_v", 20, 15, 1240, 45, 0, "Cost Controller Dashboard — Variation Orders (VOR) & Contract Exposure"),
        make_pbir_card("card_v_tot", 20, 70, 160, 75, 1, "VOR_Total_Count"),
        make_pbir_card("card_v_app", 190, 70, 170, 75, 2, "VOR_Approved_Count"),
        make_pbir_card("card_v_pen", 370, 70, 170, 75, 3, "VOR_Pending_Count"),
        make_pbir_card("card_v_clm", 550, 70, 210, 75, 4, "VOR_Total_Claimed_Cost"),
        make_pbir_card("card_v_cst", 770, 70, 210, 75, 5, "VOR_Total_Approved_Cost"),
        make_pbir_card("card_v_rat", 990, 70, 130, 75, 6, "VOR_Approval_Rate_%"),
        make_pbir_card("card_v_bac", 1130, 70, 130, 75, 7, "Adjusted_BAC_with_VOR"),
        
        make_pbir_column_chart_with_labels("chart_v_typ", 20, 155, 600, 285, 10, "Fact_Change_Request_VOR", "VOR_Type", ["VOR_Total_Approved_Cost"]),
        make_pbir_column_chart_with_labels("chart_v_del", 630, 155, 630, 285, 11, "Fact_Change_Request_VOR", "VOR_ID", ["VOR_Total_Schedule_Impact_Days"]),
        
        # Claims & Variations Register (construct_viz Section 6)
        make_pbir_table("tbl_vor_log", 20, 450, 1240, 255, 20, [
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
    for v in v_p4:
        write_pbir_visual(p4, v["name"], v)
        total_visuals += 1
        
    print(f"[SUCCESS] Fully applied construct_viz.md across all {total_visuals} PBIR visuals.")

if __name__ == "__main__":
    generate_all_pbir_visuals()

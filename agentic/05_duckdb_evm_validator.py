"""
DuckDB PMO-EVM Analytical Engine & Model Verification Script
Project: Skjold-Class Stealth Fast Patrol MTB (Umoe Mandal)
Author: Frank Ellingsen / AI PMO Controller
"""

import duckdb
from pathlib import Path

def run_evm_analysis():
    base_dir = Path(__file__).resolve().parent.parent
    raw_dir = base_dir / "raw_csv"
    
    con = duckdb.connect(database=":memory:")
    
    # 1. Load CSVs into DuckDB in-memory tables
    con.execute(f"CREATE TABLE Dim_WBS AS SELECT * FROM read_csv_auto('{raw_dir / 'Dim_WBS.csv'}');")
    con.execute(f"CREATE TABLE Dim_Date AS SELECT * FROM read_csv_auto('{raw_dir / 'Dim_Date.csv'}');")
    con.execute(f"CREATE TABLE Fact_EVM_Periodic AS SELECT * FROM read_csv_auto('{raw_dir / 'Fact_EVM_Periodic.csv'}');")
    con.execute(f"CREATE TABLE Fact_Risk_Register AS SELECT * FROM read_csv_auto('{raw_dir / 'Fact_Risk_Register.csv'}');")
    con.execute(f"CREATE TABLE Fact_Change_Request_VOR AS SELECT * FROM read_csv_auto('{raw_dir / 'Fact_Change_Request_VOR.csv'}');")
    
    # 2. Total Baseline BAC & VOR Summary
    bac_total = con.execute("SELECT SUM(TBC) FROM Dim_WBS;").fetchone()[0]
    vor_approved = con.execute("SELECT COALESCE(SUM(Cost_Impact_Approved), 0) FROM Fact_Change_Request_VOR WHERE Status = 'Approved';").fetchone()[0]
    vor_claimed = con.execute("SELECT COALESCE(SUM(Cost_Impact_Claimed), 0) FROM Fact_Change_Request_VOR;").fetchone()[0]
    adjusted_bac = bac_total + vor_approved
    
    # 3. Monthly Time-Series S-Curve & Cumulative EVM Table
    monthly_query = f"""
    WITH periodic_agg AS (
        SELECT 
            d.Date_Key,
            d.Year_Month,
            SUM(f.PV_Incremental) AS PV_Period,
            SUM(f.EV_Calculated) AS EV_Period,
            SUM(f.AC_Incremental) AS AC_Period
        FROM Fact_EVM_Periodic f
        JOIN Dim_Date d ON f.Date_Key = d.Date_Key
        GROUP BY d.Date_Key, d.Year_Month
    ),
    cumulative_agg AS (
        SELECT 
            Date_Key,
            Year_Month,
            PV_Period,
            EV_Period,
            AC_Period,
            SUM(PV_Period) OVER (ORDER BY Date_Key) AS PV_Cum,
            SUM(EV_Period) OVER (ORDER BY Date_Key) AS EV_Cum,
            SUM(AC_Period) OVER (ORDER BY Date_Key) AS AC_Cum
        FROM periodic_agg
    )
    SELECT 
        Year_Month,
        PV_Cum,
        EV_Cum,
        AC_Cum,
        (EV_Cum - AC_Cum) AS CV,
        (EV_Cum - PV_Cum) AS SV,
        CASE WHEN AC_Cum > 0 THEN ROUND(EV_Cum / AC_Cum, 2) ELSE 1.0 END AS CPI,
        CASE WHEN PV_Cum > 0 THEN ROUND(EV_Cum / PV_Cum, 2) ELSE 1.0 END AS SPI,
        ROUND({bac_total} - EV_Cum, 0) AS Work_Remaining,
        CASE 
            WHEN ({bac_total} - AC_Cum) > 0 THEN ROUND(({bac_total} - EV_Cum) / ({bac_total} - AC_Cum), 2)
            ELSE NULL 
        END AS TCPI_BAC,
        ROUND(AC_Cum + (({bac_total} - EV_Cum) / NULLIF(EV_Cum / AC_Cum, 0)), 0) AS EAC_Standard,
        ROUND({bac_total} - (AC_Cum + (({bac_total} - EV_Cum) / NULLIF(EV_Cum / AC_Cum, 0))), 0) AS VAC_Standard
    FROM cumulative_agg
    ORDER BY Date_Key;
    """
    
    df_monthly = con.execute(monthly_query).fetchdf()
    
    # 4. Risk Analysis
    risk_summary = con.execute("""
        SELECT 
            COUNT(*) AS Total_Risks,
            COUNT(CASE WHEN Risk_Status IN ('Active', 'Open') THEN 1 END) AS Active_Risks,
            COALESCE(SUM(EMV), 0) AS Total_EMV,
            COALESCE(SUM(CASE WHEN Risk_Status IN ('Active', 'Open') THEN EMV ELSE 0 END), 0) AS Active_EMV,
            COALESCE(MAX(CASE WHEN Risk_Status IN ('Active', 'Open') THEN Schedule_Delay_Days ELSE 0 END), 0) AS Max_Schedule_Delay_Days
        FROM Fact_Risk_Register;
    """).fetchdf()
    
    # 5. WBS Level 1 EVM Performance
    wbs_l1_query = """
    WITH wbs_base AS (
        SELECT 
            WBS_L1,
            CAM,
            SUM(TBC) AS WBS_BAC
        FROM Dim_WBS
        GROUP BY WBS_L1, CAM
    ),
    fact_agg AS (
        SELECT 
            w.WBS_L1,
            w.CAM,
            SUM(f.PV_Incremental) AS Total_PV,
            SUM(f.EV_Calculated) AS Total_EV,
            SUM(f.AC_Incremental) AS Total_AC
        FROM Dim_WBS w
        LEFT JOIN Fact_EVM_Periodic f ON w.Task_ID = f.Task_ID
        GROUP BY w.WBS_L1, w.CAM
    )
    SELECT 
        b.WBS_L1,
        b.CAM,
        b.WBS_BAC,
        COALESCE(f.Total_PV, 0) AS Total_PV,
        COALESCE(f.Total_EV, 0) AS Total_EV,
        COALESCE(f.Total_AC, 0) AS Total_AC,
        (COALESCE(f.Total_EV, 0) - COALESCE(f.Total_AC, 0)) AS CV,
        (COALESCE(f.Total_EV, 0) - COALESCE(f.Total_PV, 0)) AS SV,
        ROUND(COALESCE(f.Total_EV, 0) / NULLIF(f.Total_AC, 0), 2) AS CPI,
        ROUND(COALESCE(f.Total_EV, 0) / NULLIF(f.Total_PV, 0), 2) AS SPI,
        ROUND(
            COALESCE(f.Total_AC, 0) + 
            ((b.WBS_BAC - COALESCE(f.Total_EV, 0)) / NULLIF(f.Total_EV / NULLIF(f.Total_AC, 0), 0)), 
            0
        ) AS EAC
    FROM wbs_base b
    JOIN fact_agg f ON b.WBS_L1 = f.WBS_L1 AND b.CAM = f.CAM
    ORDER BY b.WBS_BAC DESC;
    """
    df_wbs = con.execute(wbs_l1_query).fetchdf()
    
    # 6. Formatted Output in Edward Tufte Data-Ink Style
    print("=" * 115)
    print("SKJOLD-CLASS STEALTH FAST PATROL MTB — PROJECT CONTROLLER ANALYTICAL REPORT")
    print("Engine: DuckDB Analytical Engine | Source: Direct Lake Parquet / CSV Data")
    print("=" * 115)
    
    print("\n1. EXECUTIVE PROJECT SUMMARY")
    print("-" * 65)
    latest_row = df_monthly.iloc[-1]
    
    print(f"Reporting Cut-Off Date:       {latest_row['Year_Month']}")
    print(f"Original Baseline Budget:    {bac_total:>14,.0f} NOK")
    print(f"Approved VOR Scope Changes:  {vor_approved:>14,.0f} NOK  ({(vor_approved/bac_total)*100:.1f}% scope adjustment)")
    print(f"Adjusted Baseline BAC:       {adjusted_bac:>14,.0f} NOK")
    print(f"Planned Value (PV Cum):      {latest_row['PV_Cum']:>14,.0f} NOK  ({(latest_row['PV_Cum']/bac_total)*100:.1f}%)")
    print(f"Earned Value (EV Cum):       {latest_row['EV_Cum']:>14,.0f} NOK  ({(latest_row['EV_Cum']/bac_total)*100:.1f}%)")
    print(f"Actual Cost (AC Cum):        {latest_row['AC_Cum']:>14,.0f} NOK  ({(latest_row['AC_Cum']/bac_total)*100:.1f}%)")
    print(f"Cost Variance (CV):          {latest_row['CV']:>14,.0f} NOK  ({'UNDER BUDGET' if latest_row['CV'] >= 0 else 'COST OVERRUN'})")
    print(f"Schedule Variance (SV):      {latest_row['SV']:>14,.0f} NOK  ({'AHEAD OF SCHEDULE' if latest_row['SV'] >= 0 else 'BEHIND SCHEDULE'})")
    print(f"Cost Performance (CPI):      {latest_row['CPI']:>14.2f}       (Target: >= 1.00)")
    print(f"Schedule Performance (SPI):  {latest_row['SPI']:>14.2f}       (Target: >= 1.00)")
    print(f"TCPI (BAC Target):           {latest_row['TCPI_BAC']:>14.2f}")
    print(f"Standard Forecast EAC:       {latest_row['EAC_Standard']:>14,.0f} NOK")
    print(f"Variance at Completion (VAC):{latest_row['VAC_Standard']:>14,.0f} NOK  ({(latest_row['VAC_Standard']/bac_total)*100:+.2f}%)")
    print("-" * 65)
    
    print("\n2. RISK & VOR COMMERCIAL GOVERNANCE")
    print("-" * 65)
    active_emv = risk_summary['Active_EMV'][0]
    active_risks = risk_summary['Active_Risks'][0]
    max_delay = risk_summary['Max_Schedule_Delay_Days'][0]
    print(f"Active Risks Count:          {active_risks:>14}")
    print(f"Active Risk EMV Exposure:    {active_emv:>14,.0f} NOK")
    print(f"Max Risk Schedule Exposure:  {max_delay:>14} Days")
    print(f"VOR Total Claimed:           {vor_claimed:>14,.0f} NOK")
    print(f"VOR Total Approved:          {vor_approved:>14,.0f} NOK")
    print(f"VOR Settlement Ratio:        {(vor_approved/vor_claimed)*100:>13.1f}%")
    print("-" * 65)
    
    print("\n3. MONTHLY S-CURVE & EARNED VALUE TRAJECTORY (Tufte Tabular Format)")
    print("-" * 115)
    print(f"{'Period':<8} {'PV (NOK)':>12} {'EV (NOK)':>12} {'AC (NOK)':>12} {'CV (NOK)':>12} {'SV (NOK)':>12} {'CPI':>6} {'SPI':>6} {'TCPI':>6} {'EAC (NOK)':>14} {'VAC (NOK)':>13}")
    print("-" * 115)
    for _, r in df_monthly.iterrows():
        tcpi_str = f"{r['TCPI_BAC']:6.2f}" if r['TCPI_BAC'] is not None and not (isinstance(r['TCPI_BAC'], float) and (r['TCPI_BAC'] != r['TCPI_BAC'])) else "   N/A"
        print(f"{r['Year_Month']:<8} {r['PV_Cum']:>12,.0f} {r['EV_Cum']:>12,.0f} {r['AC_Cum']:>12,.0f} {r['CV']:>12,.0f} {r['SV']:>12,.0f} {r['CPI']:>6.2f} {r['SPI']:>6.2f} {tcpi_str:>6} {r['EAC_Standard']:>14,.0f} {r['VAC_Standard']:>13,.0f}")
    print("-" * 115)
    
    print("\n4. WBS LEVEL 1 PERFORMANCE BREAKDOWN")
    print("-" * 115)
    print(f"{'WBS Level 1':<34} {'CAM':<18} {'BAC (NOK)':>12} {'EV (NOK)':>12} {'AC (NOK)':>12} {'CV (NOK)':>11} {'CPI':>6} {'SPI':>6} {'EAC (NOK)':>14}")
    print("-" * 115)
    for _, r in df_wbs.iterrows():
        print(f"{r['WBS_L1']:<34} {r['CAM']:<18} {r['WBS_BAC']:>12,.0f} {r['Total_EV']:>12,.0f} {r['Total_AC']:>12,.0f} {r['CV']:>11,.0f} {r['CPI']:>6.2f} {r['SPI']:>6.2f} {r['EAC']:>14,.0f}")
    print("-" * 115)
    print("\n[SUCCESS] DuckDB Analytical Verification completed.")

if __name__ == "__main__":
    run_evm_analysis()

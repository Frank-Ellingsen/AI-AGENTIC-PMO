"""
Microsoft Fabric PySpark Lakehouse Ingestion Script
Project: Skjold-Class Stealth Fast Patrol MTB PMO Analytics
Target Lakehouse: lh_pmo (ID: CC1B34D7-B743-4ABA-8C6D-19753DA382E6)
Target Workspace: PMO_Analytics (ID: b499100a-0bb4-4e60-962e-6c066a392bc6)
"""

from pyspark.sql import SparkSession
from pyspark.sql.types import (
    StructType, StructField, StringType, IntegerType, DoubleType, DateType
)

# Initialize Spark Session for Microsoft Fabric Lakehouse
spark = SparkSession.builder.appName("PMO_Lakehouse_Ingest").getOrCreate()

# Base path to raw CSV files in OneLake or local mount
BASE_RAW_PATH = "Files/raw_csv"

# 1. Dim_WBS
schema_dim_wbs = StructType([
    StructField("Task_ID", StringType(), False),
    StructField("WBS_Code", StringType(), True),
    StructField("WBS_L1", StringType(), True),
    StructField("WBS_L2", StringType(), True),
    StructField("Task_Name", StringType(), True),
    StructField("CAM", StringType(), True),
    StructField("TBC", DoubleType(), True),
])

df_dim_wbs = (
    spark.read.option("header", "true")
    .schema(schema_dim_wbs)
    .csv(f"{BASE_RAW_PATH}/Dim_WBS.csv")
)
df_dim_wbs.write.format("delta").mode("overwrite").saveAsTable("Dim_WBS")
print("[✓] Dim_WBS written to Delta table.")

# 2. Dim_Date
schema_dim_date = StructType([
    StructField("Date_Key", IntegerType(), False),
    StructField("Year", IntegerType(), True),
    StructField("Month_Number", IntegerType(), True),
    StructField("Month_Name", StringType(), True),
    StructField("Year_Month", StringType(), True),
    StructField("Quarter", StringType(), True),
])

df_dim_date = (
    spark.read.option("header", "true")
    .schema(schema_dim_date)
    .csv(f"{BASE_RAW_PATH}/Dim_Date.csv")
)
df_dim_date.write.format("delta").mode("overwrite").saveAsTable("Dim_Date")
print("[✓] Dim_Date written to Delta table.")

# 3. Fact_EVM_Periodic
schema_fact_evm = StructType([
    StructField("Fact_ID", IntegerType(), False),
    StructField("Task_ID", StringType(), False),
    StructField("Date_Key", IntegerType(), False),
    StructField("TBC", DoubleType(), True),
    StructField("PV_Incremental", DoubleType(), True),
    StructField("EV_Calculated", DoubleType(), True),
    StructField("AC_Incremental", DoubleType(), True),
])

df_fact_evm = (
    spark.read.option("header", "true")
    .schema(schema_fact_evm)
    .csv(f"{BASE_RAW_PATH}/Fact_EVM_Periodic.csv")
)
df_fact_evm.write.format("delta").mode("overwrite").saveAsTable("Fact_EVM_Periodic")
print("[✓] Fact_EVM_Periodic written to Delta table.")

# 4. Fact_Risk_Register
schema_fact_risk = StructType([
    StructField("Risk_ID", StringType(), False),
    StructField("Task_ID", StringType(), False),
    StructField("Date_Key", IntegerType(), False),
    StructField("Risk_Category", StringType(), True),
    StructField("Risk_Description", StringType(), True),
    StructField("Probability_Score", DoubleType(), True),
    StructField("Cost_Impact_Expected", DoubleType(), True),
    StructField("EMV", DoubleType(), True),
    StructField("Schedule_Delay_Days", IntegerType(), True),
    StructField("Risk_Status", StringType(), True),
    StructField("Mitigation_Plan", StringType(), True),
    StructField("Owner_CAM", StringType(), True),
])

df_fact_risk = (
    spark.read.option("header", "true")
    .schema(schema_fact_risk)
    .csv(f"{BASE_RAW_PATH}/Fact_Risk_Register.csv")
)
df_fact_risk.write.format("delta").mode("overwrite").saveAsTable("Fact_Risk_Register")
print("[✓] Fact_Risk_Register written to Delta table.")

# 5. Fact_Change_Request_VOR
schema_fact_vor = StructType([
    StructField("VOR_ID", StringType(), False),
    StructField("Task_ID", StringType(), False),
    StructField("Date_Key", IntegerType(), False),
    StructField("VOR_Title", StringType(), True),
    StructField("VOR_Type", StringType(), True),
    StructField("Status", StringType(), True),
    StructField("Cost_Impact_Claimed", DoubleType(), True),
    StructField("Cost_Impact_Approved", DoubleType(), True),
    StructField("Schedule_Impact_Days", IntegerType(), True),
    StructField("Approved_Date", StringType(), True),
])

df_fact_vor = (
    spark.read.option("header", "true")
    .schema(schema_fact_vor)
    .csv(f"{BASE_RAW_PATH}/Fact_Change_Request_VOR.csv")
)
df_fact_vor.write.format("delta").mode("overwrite").saveAsTable("Fact_Change_Request_VOR")
print("[✓] Fact_Change_Request_VOR written to Delta table.")

print("\n[SUCCESS] All tables successfully ingested into lh_pmo in Delta Parquet format.")

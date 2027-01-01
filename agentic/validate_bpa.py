"""
Best Practice Analyzer (BPA) Validation Script
Enforces the 4 Agentic BPA Rules defined in agentic/03_agentic_bpa_rules.md
"""

import sys
import re
from pathlib import Path

APPROVED_DISPLAY_FOLDERS = {
    "01 – EVM Core",
    "02 – Variances & Indices",
    "03 – Forecasting",
    "04 – Risk",
    "05 – VOR Governance",
    "06 – RAG & Formatting",
    "07 – Schedule Dates",
    "08 – KPIs"
}

FACT_TABLES = [
    "Fact_EVM_Periodic",
    "Fact_Risk_Register",
    "Fact_Change_Request_VOR"
]

# The Power BI project holds the only copy of the model.
MODEL_DIR = Path("PMO_Model.SemanticModel") / "definition"

def parse_tmdl_measures(measures_file: Path):
    content = measures_file.read_text(encoding="utf-8")
    
    # Regular expression to parse measure blocks with optional preceding /// doc-comment
    measure_pattern = re.compile(
        r"(?:((?:\t*///[^\n]*\n)+)\s*)?\t*measure\s+(?:'([^']+)'|([a-zA-Z0-9_%]+))\s*=\s*(.*?)(?=\n\t*(?:///|measure|partition)|\Z)",
        re.DOTALL
    )
    
    measures = []
    for match in measure_pattern.finditer(content):
        doc_comment = match.group(1)
        name = match.group(2) or match.group(3)
        body = match.group(4)
        
        # Extract display folder
        df_match = re.search(r"displayFolder:\s*(.+)", body)
        display_folder = df_match.group(1).strip() if df_match else None
        
        # Extract description from doc_comment or inline description
        description = None
        if doc_comment:
            clean_lines = [line.strip().lstrip("/").strip() for line in doc_comment.strip().split("\n")]
            description = " ".join(clean_lines)
        else:
            desc_match = re.search(r'description:\s*"([^"]+)"', body)
            description = desc_match.group(1).strip() if desc_match else None
        
        measures.append({
            "name": name,
            "displayFolder": display_folder,
            "description": description,
            "raw": body
        })
        
    return measures

def check_bpa_01_fact_calculated_columns(base_dir: Path):
    """Rule 1: Direct Lake Optimization - Zero calculated columns in Fact tables."""
    violations = []
    tables_dir = base_dir / MODEL_DIR / "tables"
    
    for fact in FACT_TABLES:
        fact_file = tables_dir / f"{fact}.tmdl"
        if not fact_file.exists():
            violations.append(f"Missing fact table file: {fact_file}")
            continue
        
        content = fact_file.read_text(encoding="utf-8")
        # Check if any column is calculated (i.e., column <Name> = <Expression>)
        calc_col_matches = re.findall(r"column\s+['\"]?(\w+)['\"]?\s*=", content)
        if calc_col_matches:
            for col in calc_col_matches:
                violations.append(f"Fact table '{fact}' contains calculated column '{col}'")
                
    return violations

def check_bpa_02_display_folders(measures):
    """Rule 2: Naming Conventions - Every measure must be in one of the 8 designated display folders."""
    violations = []
    for m in measures:
        folder = m["displayFolder"]
        if not folder:
            violations.append(f"Measure '{m['name']}' has NO displayFolder assigned.")
        elif folder not in APPROVED_DISPLAY_FOLDERS:
            violations.append(f"Measure '{m['name']}' has invalid displayFolder: '{folder}'.")
    return violations

def check_bpa_03_relationships(base_dir: Path):
    """Rule 3: Relationship Integrity - Strict 1:N single-direction relationships from dimensions to facts."""
    violations = []
    rel_file = base_dir / MODEL_DIR / "relationships.tmdl"
    if not rel_file.exists():
        return [f"Relationships file not found at {rel_file}"]
        
    content = rel_file.read_text(encoding="utf-8")
    
    # Check for bidirectional filtering
    if "crossFilteringBehavior: bothDirections" in content or "bothDirections" in content:
        violations.append("Bi-directional cross filtering detected in relationships.tmdl")
        
    # Check that all relationships specify oneDirection
    rel_blocks = re.findall(r"relationship\s+(?:'([^']+)'|([a-zA-Z0-9_]+))\s*(.*?)(?=\nrelationship|\Z)", content, re.DOTALL)
    for name_quoted, name_unquoted, block in rel_blocks:
        name = name_quoted or name_unquoted
        if "crossFilteringBehavior: oneDirection" not in block:
            violations.append(f"Relationship '{name}' is missing single-directional cross filtering configuration.")
            
    return violations

def check_bpa_04_descriptions(measures):
    """Rule 4: Metadata Documentation - Every measure must have a descriptive string."""
    violations = []
    for m in measures:
        desc = m["description"]
        if not desc or len(desc.strip()) < 5:
            violations.append(f"Measure '{m['name']}' is missing a valid description string.")
    return violations

def main():
    base_dir = Path(__file__).resolve().parent.parent
    measures_file = base_dir / MODEL_DIR / "tables" / "_Measures.tmdl"
    
    print("=" * 70)
    print("PMO-EVM SEMANTIC MODEL - BEST PRACTICE ANALYZER (BPA) GATEWAY")
    print("Target Model: PMO_Model (Direct Lake / Skjold-Class PMO)")
    print("=" * 70)
    
    if not measures_file.exists():
        print(f"[FAIL] Measures file not found: {measures_file}")
        sys.exit(1)
        
    measures = parse_tmdl_measures(measures_file)
    print(f"[*] Parsed {len(measures)} DAX measures from _Measures.tmdl\n")
    
    # Run Checks
    bpa1 = check_bpa_01_fact_calculated_columns(base_dir)
    bpa2 = check_bpa_02_display_folders(measures)
    bpa3 = check_bpa_03_relationships(base_dir)
    bpa4 = check_bpa_04_descriptions(measures)
    
    passed_all = True
    
    # Report BPA-01
    if bpa1:
        print("[FAIL] BPA-01: Direct Lake Optimization (Calculated Columns in Facts)")
        for v in bpa1:
            print(f"       - {v}")
        passed_all = False
    else:
        print("[PASS] BPA-01: Direct Lake Optimization (0 calculated columns in fact tables)")
        
    # Report BPA-02
    if bpa2:
        print("[FAIL] BPA-02: Display Folders Governance")
        for v in bpa2:
            print(f"       - {v}")
        passed_all = False
    else:
        print(f"[PASS] BPA-02: Display Folders Governance (All {len(measures)} measures mapped to standard 8 folders)")
        
    # Report BPA-03
    if bpa3:
        print("[FAIL] BPA-03: Star Schema Relationship Integrity")
        for v in bpa3:
            print(f"       - {v}")
        passed_all = False
    else:
        print("[PASS] BPA-03: Star Schema Relationship Integrity (Strict 1:N single-directional filtering)")
        
    # Report BPA-04
    if bpa4:
        print("[FAIL] BPA-04: Metadata Documentation & Measure Descriptions")
        for v in bpa4:
            print(f"       - {v}")
        passed_all = False
    else:
        print(f"[PASS] BPA-04: Metadata Documentation (100% of measures have complete descriptions)")
        
    print("-" * 70)
    if passed_all:
        print(">>> ALL BPA RULES PASSED (4/4). Model is 100% compliant for Fabric promotion.")
        print("-" * 70)
        sys.exit(0)
    else:
        print(">>> BPA GATEWAY FAILED. Resolve violations before promotion.")
        print("-" * 70)
        sys.exit(1)

if __name__ == "__main__":
    main()

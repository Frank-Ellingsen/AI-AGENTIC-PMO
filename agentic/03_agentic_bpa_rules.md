# 03 — Agentic Best Practice Analyzer (BPA) Rules

When reviewing or generating semantic models, the AI agent must enforce these rules automatically:

1. **Direct Lake Optimization (`CheckFactCalculatedColumns`):** Fails if any calculated column is detected in `Fact_EVM_Periodic`, `Fact_Risk_Register`, or `Fact_Change_Request_VOR`.
2. **Naming Conventions (`CheckMeasureDisplayFolders`):** Fails if a measure is not assigned to one of the 8 designated display folders.
3. **Relationship Integrity (`CheckSingleDirectionRelationships`):** Fails if any relationship uses both-direction cross-filtering. Must use strict 1:N single-direction from dimensions to facts.
4. **Metadata Documentation (`CheckMeasureDescriptions`):** Fails if any measure lacks a descriptive string in its TMDL metadata definition.S

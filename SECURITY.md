# 🔒 Security Policy

## Supported Versions

| Version / Branch | Supported |
| :--- | :--- |
| `main` | ✅ Active Support |
| `releases/*` | ✅ Security Patches |

---

## 🛡️ Data Privacy & Defense Information Handling

The **AI Agentic PMO** platform is designed for high-assurance maritime, aerospace, and defense project controlling environments:

1. **Synthetic & Anonymized Reference Datasets**:
   - All sample numbers in `raw_csv/` are synthetic benchmarks modeled for analytical validation.
   - Do NOT commit proprietary, classified, or export-controlled (ITAR/EAR/NATO Restricted) operational data to public repositories.
2. **Local-First Architecture**:
   - All data audits (`DuckDB`), semantic model sync (`TMDL`), and report generators operate 100% locally on your machine without transmitting telemetry or financial actuals to third-party endpoints.

---

## 🚨 Reporting a Vulnerability

If you discover a security vulnerability or sensitive data leak in this repository:
1. Do **NOT** create a public GitHub Issue.
2. Email the Lead Project Controller & Maintainer (**Frank Ellingsen**) directly with details and reproduction steps.
3. Vulnerabilities will be addressed and patched promptly in the `main` branch.

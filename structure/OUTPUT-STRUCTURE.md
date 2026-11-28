# Output structure (anonymized)

This is what `scripts/init_workspace.py` creates in the user's project. Each folder holds one
layer of the assessment. It is the structure of a completed engagement with all
company-specific content removed; typical counts are shown to indicate scale.

```
<company>-cobit7-assessment/
├── assessment-state.json              phase, gate status, counts, last validation
├── 00-governance/                     scope, evidence, decisions, assumptions
│   ├── assessment-charter.md
│   ├── company-profile.md
│   ├── decision-log.csv               DEC-001...   (~20)
│   ├── evidence-register.csv          EVD-001...   (~45)
│   ├── facts-assumptions-open-questions.csv   FA-001...
│   ├── open-questions-register.csv    OQ-001...
│   └── sample-evidence/               optional, filenames carry SIMULATED
├── 01-business/                       goals, processes
│   ├── business-goals.csv             BG-01...     (~7)
│   ├── business-process-register.csv  BPR-001...   (~6)
│   └── goal-cascade.md
├── 02-current-state/                  enterprise architecture (TOGAF B-D)
│   ├── infrastructure-asset-register.csv   AST-...
│   ├── application-register.csv       APP-...      (~12)
│   ├── data-asset-register.csv        DATA-...     (~10)
│   ├── third-party-register.csv       TP-...
│   ├── security-control-inventory.csv CTL-001...   (~20)
│   ├── baseline-target-gap-matrix.csv GAP-01...    (~14)
│   ├── enterprise-architecture-layers.md, architecture-principles.md
│   ├── technology-summary.md, backup-bcp-dr-assessment.md
├── 03-cobit/                          COBIT 7 assessment
│   ├── cobit-objective-register.csv   40 objectives (prefilled IDs)
│   ├── control-disposition-register.csv   ACCEPTED / PARTIAL / NOT_APPLICABLE
│   ├── objective-coverage-matrix.csv  practice areas (~68)
│   ├── capability-practice-ratings.csv
│   ├── findings-register.csv          FND-001...   (~10)
│   ├── traceability-matrix.csv        TR-001...    (~14)
│   └── design-factor-tailoring.md, governance-system-components.md,
│       assessment-methodology.md, capability-assessment-summary.md, cobit7-coverage-summary.md
├── 04-risk/                           appetite, BIA, risks
│   ├── risk-appetite-statement.md
│   ├── bia-data-collection.csv
│   ├── risk-register.csv              ERR-001...   (~15)
│   └── downtime-and-threat-model.md, comprehensive-threat-and-financial-exposure-matrix.md,
│       technology-data-process-risk-mapping.md
├── 05-governance-model/               who decides
│   ├── raci.csv, stakeholder-map.csv
│   └── organization-model.md, role-cards.md, steering-committee-charter.md
├── 06-metrics/
│   ├── kpi-register.csv (~15), kri-register.csv (~16), kci-register.csv (~10)
│   └── metrics-governance-framework.md
├── 07-policies-processes/
│   ├── policy-register.csv, process-register.csv
│   ├── policies/POL-001-*.md ...      (~16)
│   ├── sops/PROC-001-*.md ...         (~25)
│   └── governance-communication-plan.md, regulatory-compliance-matrix.md
├── 08-finance/
│   ├── finance-inputs.json            inputs for scripts/calc_finance.py
│   ├── budget-data-request.csv        FIN-01...
│   └── profit-baseline.md, roi-model.md, downtime-cost-model.md
├── 09-roadmap/
│   ├── transformation-roadmap.csv     INIT-001...  (~15)
│   └── migration-plan.md, togaf-phases-e-to-h.md
└── 10-report/
    ├── report-outline.md
    └── final-report.md                narrative + generated tables + appendices A-F
```

## Output contract

- CSV files are UTF-8 with BOM, one header row, commas, quoted fields where needed.
- Markdown documents cite IDs in the exact formats in `references/id-schemes.md`.
- Nothing in the delivered package refers to the skill, and no scratch or backup files
  (`.ps1`, `.bak`, scratch folders) are included; `scripts/package.py` enforces this.

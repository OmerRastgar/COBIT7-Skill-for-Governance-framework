# ID schemes

`scripts/validate.py` resolves every ID it finds in any file against the register that
owns it. Use these formats exactly; the validator matches them with a regular expression.

| Prefix | Meaning | Owning register | Format |
|---|---|---|---|
| BG | Business goal | `01-business/business-goals.csv` | BG-01 |
| BPR | Business process | `01-business/business-process-register.csv` | BPR-001 |
| AST | Infrastructure asset | `02-current-state/infrastructure-asset-register.csv` | AST-001 |
| APP | Application | `02-current-state/application-register.csv` | APP-001 |
| DATA / DTA | Data asset | `02-current-state/data-asset-register.csv` | DATA-001 |
| TP | Third party | `02-current-state/third-party-register.csv` | TP-001 |
| CTL | Company control | `02-current-state/security-control-inventory.csv` | CTL-001 |
| GAP | Baseline/target gap | `02-current-state/baseline-target-gap-matrix.csv` | GAP-01 |
| BIA | Business impact record | `04-risk/bia-data-collection.csv` | BIA-001 |
| ERR | Risk | `04-risk/risk-register.csv` | ERR-001 |
| FND | Finding | `03-cobit/findings-register.csv` | FND-001 |
| TR | Traceability thread | `03-cobit/traceability-matrix.csv` | TR-001 |
| EVD | Evidence | `00-governance/evidence-register.csv` | EVD-001 |
| DEC | Decision | `00-governance/decision-log.csv` | DEC-001 |
| FA | Fact / assumption | `00-governance/facts-assumptions-open-questions.csv` | FA-001 |
| OQ | Open question | `00-governance/open-questions-register.csv` | OQ-001 |
| STK | Stakeholder | `05-governance-model/stakeholder-map.csv` | STK-01 |
| RACI | RACI activity | `05-governance-model/raci.csv` | RACI-01 |
| KPI / KRI / KCI | Metrics | `06-metrics/*.csv` | KPI-001 |
| POL | Policy | `07-policies-processes/policy-register.csv` | POL-001 |
| PROC | Procedure | `07-policies-processes/process-register.csv` | PROC-001 |
| FIN | Finance item | `08-finance/budget-data-request.csv` | FIN-01 |
| INIT | Initiative | `09-roadmap/transformation-roadmap.csv` | INIT-001 |

COBIT objectives use the working labels `EDM01..05`, `APO01..14`, `BAI01..11`,
`DSS01..06`, `MEA01..04` (40 in total); see `cobit7-notes.md`.

## Rules

- IDs are never reused. A retired item stays in its register with status `Retired` and a
  decision-log entry; do not delete the row.
- Every file that mentions an ID must use the exact string, so searches and validation work.
- New register rows are appended; renumbering breaks citations in the report.

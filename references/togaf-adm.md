# TOGAF ADM as used in the assessment

TOGAF's Architecture Development Method gives the enterprise-architecture backbone.
This assessment uses phases A-H at a level appropriate to a governance study.

| Phase | Output in the repo |
|---|---|
| Preliminary / A: Architecture vision | `00-governance/assessment-charter.md`, `01-business/goal-cascade.md`, scope and stakeholders |
| B: Business architecture | `01-business/business-process-register.csv`, organisation model, RACI |
| C: Information systems architecture | `02-current-state/application-register.csv`, `data-asset-register.csv`, data classification |
| D: Technology architecture | `02-current-state/infrastructure-asset-register.csv`, `technology-summary.md`, network and connectivity |
| Gap analysis (B-D) | `02-current-state/baseline-target-gap-matrix.csv` (GAP-IDs) |
| E: Opportunities and solutions | `09-roadmap/transformation-roadmap.csv` (INIT-IDs), dependencies |
| F: Migration planning | `09-roadmap/migration-plan.md`: waves 0-3, budget profile, steering committee |
| G: Implementation governance | `05-governance-model/steering-committee-charter.md`, stakeholder map |
| H: Change management | `07-policies-processes/governance-communication-plan.md`, review cadence |

## Four layers

Record baseline and target for Business, Application, Data and Technology. Each gap in the
matrix gets: layer, domain, baseline, target, the gap, the initiative that closes it,
priority, the risks it reduces (ERR-IDs) and the architecture principle behind it.

## Architecture principles

Write 6-8 principles (P1..Pn), each with a statement, rationale and implication, for
example "single source of truth for master data" or "protect the crown-jewel data first".
Principles justify gaps and prioritise initiatives.

## Critical asset mapping

Rank processes by business criticality (BPR), then map the applications, data and
infrastructure each depends on. Assets that carry a high-criticality process and have no
resilience become the first risks and the first migration wave.

## Migration waves

| Wave | Content |
|---|---|
| 0 | Mobilise: sponsor, governance, quick wins, evidence gathering |
| 1 | Close the gaps behind the highest-scoring risks (identity, backup, segregation of duties) |
| 2 | Build detection, response, supplier and data controls |
| 3 | Embed: metrics, assurance, continuous improvement |

Assign every initiative to a wave and an owner. Total cost must equal the ROI model.

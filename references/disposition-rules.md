# Disposition rules: every objective and control is accepted or not applicable

The assessment is not complete while any COBIT objective or company control is undecided.
The decision is recorded in `03-cobit/control-disposition-register.csv`, one row per item,
and the validator blocks the report until the register is complete.

## Items that need a disposition

- **Every one of the 40 COBIT objectives** listed in `03-cobit/cobit-objective-register.csv`.
- **Every control** in `02-current-state/security-control-inventory.csv` (CTL-IDs).

## The three outcomes

| Disposition | Meaning | Required fields |
|---|---|---|
| `ACCEPTED` | Applicable and in scope. The company must meet it. | Rationale (which BG / ERR / regulation makes it apply); at least one of: a control (CTL), evidence (EVD), a finding (FND) or an initiative (INIT) behind it |
| `PARTIAL` | Applicable to part of the organisation, or only some practices apply. | Rationale **and** a stated scope limit (which entity, site, system or practice is excluded and why) |
| `NOT_APPLICABLE` | Does not apply to this company in its context. | A specific reason (not "not needed"), the fact it rests on (FA-ID or EVD-ID), a decision owner, a DEC-ID, and a review date |

## How to decide (ask in this order)

1. Does any business goal or regulation depend on it? -> `ACCEPTED`.
2. Does any scored risk (ERR) in the register touch the process it governs? -> `ACCEPTED`.
3. Does the company carry out the activity at all (for example, does it build software or
   run an in-house data centre)? If not -> candidate `NOT_APPLICABLE`.
4. Is the activity outsourced? The objective is still `ACCEPTED`, but the control moves to
   the third party and is evidenced by a contract, SLA, or assurance report (TP-ID).
   Outsourcing alone is not a reason for `NOT_APPLICABLE`: accountability stays with the company.
5. Does it apply only in one site or entity? -> `PARTIAL` with the scope limit.

## Common candidates for NOT_APPLICABLE or PARTIAL

Start from what the company does not do, then check the rules above. Most objectives stay
`ACCEPTED`; these are the places where a different answer is usually right.

| Company fact | Objectives or controls to look at | Usual outcome |
|---|---|---|
| No research, development or product innovation (service company) | Innovation and emerging-technology practices | `PARTIAL` (keep the technology-watch part) or `NOT_APPLICABLE` with the fact cited |
| Builds no software, or one small application | Solution build and development practices, SDLC controls | `PARTIAL`, limited to the application that exists |
| Everything outsourced to cloud | Infrastructure, operations, hosting | `ACCEPTED`, with the provider as evidence source; never `NOT_APPLICABLE` |
| No in-house operational technology | OT-specific practices (COBIT has none as a separate objective; handle under third-party and security objectives) | Note the fact; no separate row needed |
| No financial regulator | Financial-regulator obligations only | Narrow the scope of compliance objectives (`PARTIAL`); other obligations remain |
| One site, no plants | Site or entity-specific controls | `PARTIAL` with the sites listed |

Cite the fact (FA-ID) in every rationale. A real `NOT_APPLICABLE` is rare, and a short list
with strong reasons is more credible than a long list with weak ones.

## Guard rails

- Never mark an item `NOT_APPLICABLE` to remove a gap. If the control is missing but the
  risk exists, the item is `ACCEPTED` and the gap becomes a finding.
- A `NOT_APPLICABLE` objective cannot be the only link for a risk. If a risk points at it,
  re-decide.
- Present proposed `NOT_APPLICABLE` items to the user in one batch and wait for a yes;
  these are the decisions the user owns. Log each confirmed one in the decision log.
- `PARTIAL` is not a place to park undecided items.

## What the validator checks

1. Every objective and CTL has exactly one row.
2. Disposition is one of the three values.
3. `NOT_APPLICABLE` rows have rationale, owner, DEC-ID and review date; the DEC-ID exists.
4. `PARTIAL` rows have a scope limit.
5. `ACCEPTED` rows are backed by at least one CTL, EVD, FND or INIT.
6. No risk's COBIT link points only to `NOT_APPLICABLE` objectives.

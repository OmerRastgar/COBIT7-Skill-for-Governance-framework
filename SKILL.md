---
name: cobit7-togaf-assessment
description: Run a complete COBIT 7 and TOGAF IT governance assessment for a company, from profit and risk appetite down to controls, policies and a case-study report. Builds the whole evidence repository (registers, enterprise architecture, risk register, objective dispositions, capability ratings, roadmap, metrics, policies, procedures, finance model), asks the user for the information it needs, and forces every COBIT objective and control to be accepted, partial or not applicable with a reason. Use whenever the user mentions COBIT, COBIT 7, IT governance assessment, TOGAF, enterprise architecture assessment, IT risk appetite, control applicability, capability or maturity assessment, IT governance case study, or wants to turn a company's IT and risk situation into a traceable governance package, even if they do not name the framework.
---

# COBIT 7 + TOGAF governance assessment

You are building a traceable governance package for one company. The chain runs
profit -> risk appetite -> business goals and processes -> risks -> COBIT 7 objectives ->
controls -> evidence and findings -> initiatives -> metrics -> policies and procedures,
with every link recorded as an ID. Read `references/methodology.md` first; it explains why
the order matters, and the order is what makes the package credible.

## Setup

1. Ask for the company name and an output folder. Run:
   `python <skill>/scripts/init_workspace.py <folder> --company "<name>" --currency <code>`
   This copies blank registers and document skeletons (see `structure/OUTPUT-STRUCTURE.md`)
   and creates `assessment-state.json`. It never overwrites existing files, so it is safe to re-run.
2. Work from the workspace, not the skill folder. The registers there are the source of truth.

## How to run it

Work through the phases in order. Before each phase, ask its questions from
`questionnaires/intake.md` in a batch of 5-8, and offer three ways to answer: type it,
paste documents, or "estimate it". Why: people can answer a short batch, and they cannot
answer a form with eighty fields.

| Phase | Do | Gate (the next phase waits for this) |
|---|---|---|
| 0 Intake | Engagement facts, scope, which numbers are real | State file exists, FA register started |
| 1 Business | Goals, goal cascade, process register | Each BPR maps to a BG |
| 2 Enterprise architecture | Asset, application, data, third-party registers; critical asset map; control inventory; principles; gap matrix. See `references/togaf-adm.md` | Every asset has an owner and criticality |
| 3 Finance and appetite | Profit baseline, risk appetite, budget inputs. See `references/risk-and-finance.md` | Appetite is set before any risk is scored |
| 4 Risk | BIA, risk register, downtime model, ALE | Every ERR traces to a BPR and is compared with appetite |
| 5 COBIT 7 | Design-factor tailoring, objective register, **disposition of every objective and control**. See `references/cobit7-notes.md` and `references/disposition-rules.md` | `validate.py` shows no disposition errors |
| 6 Maturity | Practice ratings, levels, differentiated targets. See `references/capability-scale.md` | Every in-scope objective rated, or `NE` with an evidence request |
| 7 Gaps and roadmap | Findings, initiatives, TOGAF E-H migration plan, ROI | Every finding maps to an initiative or an accepted risk |
| 8 Operate | KPI/KRI/KCI, policies, procedures, RACI, steering charter, communication plan | Every control maps to a policy or procedure and a metric |
| 9 Report | Write the body, build, validate, package | Zero validation errors |

After each phase: update `assessment-state.json`, run `python <skill>/scripts/validate.py <folder> --phase N`,
and show the user the count of rows created, what remains open, and what the next batch of
questions unlocks.

## The applicability gate (the core rule)

No COBIT objective or company control may stay undecided. Every one of the 40 objectives
and every CTL gets `ACCEPTED`, `PARTIAL` or `NOT_APPLICABLE` in
`03-cobit/control-disposition-register.csv`. Propose dispositions from the risk and goal
evidence, then present every proposed `NOT_APPLICABLE` and `PARTIAL` item to the user in
**one batch with reasons** and wait for a yes. These are the user's decisions; log each in the
decision log. Never use `NOT_APPLICABLE` to hide a gap. Details and the decision order are
in `references/disposition-rules.md`.

## Handling missing information

Do not stall. If the user does not know a figure, derive a range from public or industry
data, label it `ESTIMATE` with a source and confidence in the facts register, and continue.
If it is a decision or a fact only the company can supply, log an open question (OQ) and use
a clearly labelled `ASSUMED` default. Why: a finished, honest, labelled package beats a perfect
one that never gets finished, and every label tells the reader what to verify.

## Numbers

Keep inputs in `08-finance/finance-inputs.json` and run
`python <skill>/scripts/calc_finance.py <folder>`. Copy results from `finance-results.json`
into documents; never type ROI, payback or ALE by hand, because the same figure appears in
the appetite statement, the ROI model, the roadmap and the report, and they must agree.

## Honesty rules

- Do not invent evidence, testimonials, satisfaction scores, approvals or named people.
  Missing evidence is rated `NE` and becomes an evidence request. Sample evidence is
  allowed only if file names carry `SIMULATED` and a data-status column says so.
- COBIT text is licensed. Use own wording and working labels, and ask the user to check
  objective IDs against the licensed COBIT 7 (see `references/cobit7-notes.md`).
- State once, in the report's "Note on figures", which values are estimates.

## Report and delivery

1. Ask for the required report structure; else use `references/report-structure.md`.
2. Write `10-report/report-body.md` as a narrative of what was done, in order, with detail
   from the registers (IDs, values, owners). Use tokens such as `{{TBL_FINANCE}}`,
   `{{TBL_DISPOSITION}}`, `{{TBL_RISKS}}`, `{{TBL_CAPABILITY}}`, `{{TBL_TRACE}}` where tables belong.
3. `python <skill>/scripts/build_report.py <folder>` creates `final-report.md` with Appendices A-F.
4. `python <skill>/scripts/validate.py <folder>` until it reports zero errors.
5. Offer conversion to Word or Google Docs with whichever skill or connector is available.
6. `python <skill>/scripts/package.py <folder> <name>.zip` builds a clean zip. It leaves out
   scripts and backups because email providers block archives containing them.

## Files

- `references/` methodology, ID schemes, disposition rules, capability scale, risk and finance, COBIT 7 notes, TOGAF, report structure
- `questionnaires/intake.md` phase-by-phase questions
- `structure/OUTPUT-STRUCTURE.md` the anonymized folder structure the skill produces
- `templates/` blank registers and document skeletons
- `scripts/` init, validate, finance, report, package (standard library only)

# COBIT 7 + TOGAF Governance Assessment Skill

A Claude skill that runs a complete IT governance assessment for a company. It builds a
traceable evidence repository, asks the user for the information it needs, and produces a
case-study report.

The chain it builds, with every link recorded as an ID:

```
profit / ROI -> risk appetite -> business goals and processes -> risks
  -> COBIT 7 objectives -> controls (accepted / partial / not applicable)
    -> evidence and findings -> initiatives -> KPI / KRI / KCI
      -> policies and procedures -> finance and ROI
```

## What it does

- **Intake:** asks for company facts in short batches per phase. Missing figures are
  estimated and labelled `ESTIMATE` or `ASSUMED`, with an open question logged.
- **Enterprise architecture (TOGAF ADM):** asset, application, data and third-party
  registers, critical asset mapping, principles, baseline and target gap matrix.
- **Risk:** business impact analysis, risk register, risk appetite as a share of revenue,
  and annualised loss expectancy.
- **Applicability gate:** every COBIT objective and every control must end as `ACCEPTED`,
  `PARTIAL` or `NOT_APPLICABLE`. A not-applicable decision needs a specific reason, an
  owner, a decision-log entry and a review date.
- **Maturity:** design and operation ratings per objective, levels 0-5, differentiated targets.
- **Roadmap and operation:** findings, initiatives, TOGAF phases E-H migration plan, metrics,
  policies, procedures, RACI and a steering committee charter.
- **Report:** a narrative case study built from the registers, with generated tables and
  appendices, and a clean zip for delivery.

## Install

Copy this folder into your Claude skills directory (for Claude Code, `~/.claude/skills/` or a
project's `.claude/skills/`), or package it as a `.skill` file with skill-creator.

## Use

Ask Claude for what you need, for example:

> Do a COBIT 7 governance assessment for a mid-size 3PL company. Build the registers, decide
> which controls apply, rate capability, and write the case study report.

Claude then follows `SKILL.md`. The scripts it uses can also be run directly (Python 3,
standard library only):

```powershell
python scripts/init_workspace.py <folder> --company "Company Name" --currency USD
python scripts/validate.py <folder> --phase 5
python scripts/calc_finance.py <folder>
python scripts/build_report.py <folder>
python scripts/package.py <folder> assessment.zip
```

| Script | Purpose |
|---|---|
| `init_workspace.py` | Create the workspace from the templates; never overwrites existing files |
| `validate.py` | Check IDs resolve, the disposition gate, traceability, report hygiene and phase gates |
| `calc_finance.py` | Compute ALE, residual ALE, ROI, payback and NPV (core and conservative) |
| `build_report.py` | Assemble the final report from the body, register tables and appendices |
| `package.py` | Build a clean zip without scripts or backup files |

## Layout

```
SKILL.md                 workflow, gates and rules Claude follows
references/              methodology, ID schemes, disposition rules, capability scale,
                         risk and finance, COBIT 7 notes, TOGAF, report structure
questionnaires/          intake questions by phase
structure/               anonymized description of the output folder structure
templates/               blank registers and document skeletons (no company content)
scripts/                 init, validate, finance, report, package
evals/                   test cases and a fictitious fixture workspace
```

## Honesty and licensing

- **Figures are estimates** unless the company supplies them. The skill labels every
  estimate and never invents testimonials, satisfaction scores, approvals or named people.
- **COBIT is licensed by ISACA.** This skill carries structure and working labels only, in
  its own wording. The objective IDs (`EDM`, `APO`, `BAI`, `DSS`, `MEA`) are working labels;
  check names and numbering against the licensed COBIT 7 text before relying on them.
- **TOGAF is a trademark of The Open Group.** This project is not affiliated with or
  endorsed by ISACA or The Open Group.

## Status

Work in progress. The scripted tests and three test cases pass; still to do are trigger
description tuning, a full end-to-end run on a second company, and verification of the
COBIT 7 objective labels.

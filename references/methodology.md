# Methodology: from profit to policy, with traceability

The assessment starts at the top of the business, not at the technology. A governance
system is only credible if every control can be explained as the answer to a risk, and
every risk as a threat to something the business cares about (profit, revenue, licence to
operate). The workflow therefore runs in one direction and each link is recorded as an ID.

## The chain

```
Profit / ROI baseline (FIN)
  -> Risk appetite (thresholds as % revenue / EBITDA)
    -> Business goals (BG)  -> Business processes (BPR)
      -> Risks (ERR), scored against appetite
        -> COBIT 7 objectives (tailored by design factors)
          -> Company controls (CTL)  [each with a disposition: ACCEPTED / PARTIAL / NOT_APPLICABLE]
            -> Evidence (EVD)  -> Findings (FND)
              -> Initiatives (INIT)  -> Metrics (KPI / KRI / KCI)
                -> Policies (POL) / Procedures (PROC)  -> Finance (FIN) / ROI
```

`03-cobit/traceability-matrix.csv` holds one row per end-to-end thread. A thread is complete
when every column is filled with an ID that exists in its register.

## Why each phase exists

| Phase | Why it comes here |
|---|---|
| Business and finance first | Appetite and materiality can only be set against what the company earns. Without a profit baseline, "high risk" has no meaning. |
| Enterprise architecture before risk | You cannot score a risk on an asset you have not mapped. EA gives the asset, application, data and third-party inventory and the critical asset map. |
| Risk before COBIT | COBIT objectives are selected because of risks and goals, not the reverse. Tailoring by design factors needs the risk profile. |
| Disposition before maturity | Maturity is only meaningful for objectives in scope. Marking out-of-scope objectives with a reason keeps the rating honest. |
| Maturity before roadmap | Gaps between current and target capability become findings, then initiatives. |
| Metrics, policies, procedures last | They operationalise the controls that survived the earlier gates. |

## Four layers of enterprise architecture (TOGAF ADM)

Business, Application, Data, Technology. Record baseline, target, and the gap in
`02-current-state/baseline-target-gap-matrix.csv`, with a principle (P1..Pn) behind each
gap. See `togaf-adm.md`.

## Honesty rules

- Anything not provided by the company is **ESTIMATE** or **ASSUMED**, and goes in
  `00-governance/facts-assumptions-open-questions.csv` with a source and confidence.
- Sample evidence files must carry a "simulated" marker in the file name and a data-status
  column. Never present simulated data as confirmed evidence.
- Do not invent testimonials, satisfaction scores, real approvals or named people. Plan a
  survey metric instead and say it is planned.
- COBIT text is licensed. Use own wording and working labels (see `cobit7-notes.md`).

# Case-study report

`scripts/build_report.py` assembles the numbers, tables and appendices. The narrative body
is written by Claude from the repo, following this structure. Ask the user for the required
section list if their course or client supplies one; use the default below otherwise.

## Default structure

1. Introduction: purpose, scope, approach, and a "Note on figures" stating which values are estimates.
2. Company profile: structure, products and services, systems landscape, regulatory context, strategic goals.
3. Implementation of COBIT 7: how it was carried out, in the order it happened.
   - Business and finance baseline, risk appetite
   - Enterprise architecture and critical asset mapping
   - Risk assessment (BIA, ERR, ALE)
   - COBIT 7 tailoring and objective dispositions (accepted / partial / not applicable)
   - Capability and maturity assessment
   - Findings, roadmap (TOGAF E-H), policies, procedures, metrics
4. Results and outcomes: alignment, efficiency, satisfaction measures; case examples drawn
   from the registers (use real IDs and values); stakeholder feedback only if genuinely collected.
5. Challenges and lessons learned.
6. Conclusion.
7. Appendices: file index, ID catalogue, decision log, traceability matrix, capability ratings, open questions.

## Writing rules

- Tell the process as it was carried out. The reader (an instructor or a board) should see
  how the work started, what was done and how each requirement was satisfied.
- Add detail to every example: IDs, values, owners, and the register they came from.
- Cite documents by path and items by ID. Every register item should appear somewhere in
  the report or its appendices.
- State once, early, that the figures are estimates; do not repeat disclaimers in every paragraph.
- Do not mention the brief, the template, or "illustrative samples" in the report. If
  sample evidence exists, describe the evidence-gathering plan and the results as data
  statuses in the register, not as a disclaimer.
- No invented testimonials or satisfaction scores. Use planned surveys (KPI) and say when they run.
- Check numbers across documents with `validate.py` before finishing.

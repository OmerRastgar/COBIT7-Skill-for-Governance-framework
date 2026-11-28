# Risk appetite, quantification and ROI

All amounts are in the company's currency. Where the company does not provide figures,
derive them from public or industry data, label them ESTIMATE, and give a low / midpoint /
high range. `scripts/calc_finance.py` does the arithmetic from `08-finance/finance-inputs.json`.

## 1. Profit baseline (`08-finance/profit-baseline.md`)

Revenue (midpoint), gross margin, operating cost, EBITDA, and the annual IT budget. Record
the source and confidence of each number as a FIN-ID.

## 2. Risk appetite (`04-risk/risk-appetite-statement.md`)

State appetite by category (strategic, operational, cyber, compliance, financial, people,
third party) as Averse / Minimal / Cautious / Open. Then give **financial thresholds as a
percentage of revenue and of EBITDA**: for example, an annualised loss expectancy (ALE)
ceiling as a share of revenue. Fix escalation authority by residual score (5x5 scale):

| Residual score | Treatment authority |
|---|---|
| 1-4 | Risk owner accepts |
| 5-9 | Functional head accepts |
| 10-14 | Executive / steering committee accepts |
| 15-25 | Board or owner decides; must have a funded treatment plan |

Set appetite before scoring risks; otherwise "within appetite" is meaningless.

## 3. Quantification

- **SLE** (single loss expectancy) = asset value or per-event loss.
- **ARO** (annual rate of occurrence) = events per year (0.1 = once in ten years).
- **ALE** = SLE x ARO. Sum over risks for the baseline ALE; compare to the appetite ceiling.
- **Residual ALE** = ALE after the proposed controls; control effectiveness reduces SLE or ARO.
- Downtime loss = hourly disruption cost x expected hours; derive the hourly cost from
  revenue per operating hour and any penalties (see `08-finance/downtime-cost-model.md`).
- Use ranges (low / mid / high) and keep a conservative case.

## 4. Investment case (`08-finance/roi-model.md`)

| Measure | Formula |
|---|---|
| Programme cost | Sum of initiative costs by year (capex + opex) |
| Annual benefit | Baseline ALE - residual ALE, plus efficiency gains if evidenced |
| ROI | (total benefit - total cost) / total cost |
| Payback | Months until cumulative benefit exceeds cumulative cost |
| NPV | Sum of (benefit - cost) / (1 + r)^t, with r stated (illustrative rate) |

Always show a **core** case and a **conservative** case (for example benefits x 0.7 and
costs x 1.1). Keep the discount rate and the ramp-up assumptions visible.

## 5. Consistency checks

- The baseline ALE in the appetite statement, the ROI model and the report must match.
- Each initiative cost in `09-roadmap/transformation-roadmap.csv` must sum to the programme
  cost in the ROI model.
- ROI and payback must be recomputed by the script, never typed by hand.

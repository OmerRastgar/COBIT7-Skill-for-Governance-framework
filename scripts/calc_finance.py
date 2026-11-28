#!/usr/bin/env python3
"""Compute ALE, residual ALE, appetite position, ROI, payback and NPV.

Usage:
    python calc_finance.py <workspace>

Reads  <workspace>/08-finance/finance-inputs.json
Writes <workspace>/08-finance/finance-results.json and prints a summary.
Never type these figures by hand in documents; copy them from the results file so every
document agrees.
"""
import json, os, sys


def payback_months(costs, benefits):
    """Spread each year evenly over 12 months; return first month cumulative net >= 0."""
    cum = 0.0
    month = 0
    went_negative = False
    for c, b in zip(costs, benefits):
        for _ in range(12):
            month += 1
            cum += (b - c) / 12.0
            if cum < 0:
                went_negative = True
            elif went_negative:
                return month
    return None if went_negative else 0


def case(costs, benefits, rate):
    tc, tb = sum(costs), sum(benefits)
    roi = (tb - tc) / tc if tc else None
    npv = sum((b - c) / (1 + rate) ** (i + 1) for i, (c, b) in enumerate(zip(costs, benefits)))
    return {'total_cost': tc, 'total_benefit': tb, 'roi_pct': None if roi is None else roi * 100,
            'payback_months': payback_months(costs, benefits), 'npv': npv}


def main():
    ws = sys.argv[1]
    p = os.path.join(ws, '08-finance', 'finance-inputs.json')
    d = json.load(open(p, encoding='utf-8'))

    base = sum(r['sle'] * r['aro'] for r in d['risks'])
    resid = sum(r.get('residual_sle', r['sle']) * r.get('residual_aro', r['aro']) for r in d['risks'])
    rev, ebitda = d['revenue']['mid'], d['ebitda']['mid']
    ceiling = rev * d['appetite_ale_pct_revenue'] / 100

    ramp = d['benefit_ramp']
    costs = d['program_cost_by_year']
    if len(ramp) != len(costs):
        sys.exit('benefit_ramp and program_cost_by_year must have the same length')
    annual = base - resid
    benefits = [annual * r for r in ramp]
    rate = d['discount_rate']

    cons = d['conservative']
    c_costs = [c * cons['cost_factor'] for c in costs]
    c_ben = [b * cons['benefit_factor'] for b in benefits]

    out = {
        'currency': d['currency'], 'unit': d['unit'],
        'baseline_ale': base, 'residual_ale': resid, 'annual_risk_reduction': annual,
        'baseline_ale_pct_revenue': base / rev * 100 if rev else None,
        'baseline_ale_pct_ebitda': base / ebitda * 100 if ebitda else None,
        'residual_ale_pct_revenue': resid / rev * 100 if rev else None,
        'appetite_ceiling': ceiling,
        'baseline_over_ceiling': base > ceiling,
        'residual_within_ceiling': resid <= ceiling,
        'core': case(costs, benefits, rate),
        'conservative': case(c_costs, c_ben, rate),
        'discount_rate': rate,
    }
    json.dump(out, open(os.path.join(ws, '08-finance', 'finance-results.json'), 'w', encoding='utf-8'), indent=2)

    f = lambda x: 'n/a' if x is None else f'{x:,.1f}'
    print(f"Baseline ALE {f(base)} ({f(out['baseline_ale_pct_revenue'])}% revenue), residual {f(resid)}, ceiling {f(ceiling)}")
    for k in ('core', 'conservative'):
        c = out[k]
        print(f"{k:12s} cost {f(c['total_cost'])} benefit {f(c['total_benefit'])} ROI {f(c['roi_pct'])}% "
              f"payback {c['payback_months']} mo NPV {f(c['npv'])}")
    if base <= ceiling:
        print('NOTE: baseline ALE is already within appetite; check the appetite ceiling or the risk inputs.')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Create a COBIT 7 + TOGAF assessment workspace from the skill templates.

Usage:
    python init_workspace.py <target-dir> --company "Company Name" [--currency PKR]

Existing files are never overwritten, so the script is safe to re-run after the
user has started filling registers.
"""
import argparse, json, os, shutil, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.join(HERE, '..', 'templates')

PHASES = [
    '0 Intake', '1 Business', '2 Enterprise architecture', '3 Finance and appetite',
    '4 Risk', '5 COBIT 7 tailoring and dispositions', '6 Maturity', '7 Gaps and roadmap',
    '8 Policies, procedures, metrics', '9 Report and package',
]

FINANCE_INPUTS = {
    "currency": "",
    "unit": "millions",
    "revenue": {"low": 0, "mid": 0, "high": 0, "source": "", "classification": "ESTIMATE"},
    "ebitda": {"mid": 0, "source": "", "classification": "ESTIMATE"},
    "appetite_ale_pct_revenue": 1.0,
    "risks": [
        {"id": "ERR-001", "sle": 0, "aro": 0, "residual_sle": 0, "residual_aro": 0}
    ],
    "program_cost_by_year": [0, 0, 0],
    "benefit_ramp": [0.3, 0.7, 1.0],
    "discount_rate": 0.15,
    "conservative": {"benefit_factor": 0.7, "cost_factor": 1.1},
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('target')
    ap.add_argument('--company', required=True)
    ap.add_argument('--currency', default='')
    a = ap.parse_args()

    created = skipped = 0
    for root, _, files in os.walk(TEMPLATES):
        rel = os.path.relpath(root, TEMPLATES)
        os.makedirs(os.path.join(a.target, rel), exist_ok=True)
        for f in files:
            src = os.path.join(root, f)
            dst = os.path.join(a.target, rel, f)
            if os.path.exists(dst):
                skipped += 1
                continue
            if f.endswith('.md'):
                text = open(src, encoding='utf-8').read().replace('[Company]', a.company)
                open(dst, 'w', encoding='utf-8').write(text)
            else:
                shutil.copyfile(src, dst)
            created += 1

    fin = os.path.join(a.target, '08-finance', 'finance-inputs.json')
    if not os.path.exists(fin):
        d = dict(FINANCE_INPUTS)
        d['currency'] = a.currency
        json.dump(d, open(fin, 'w', encoding='utf-8'), indent=2)

    st = os.path.join(a.target, 'assessment-state.json')
    if not os.path.exists(st):
        json.dump({
            'company': a.company,
            'created': datetime.date.today().isoformat(),
            'current_phase': PHASES[0],
            'phases': {p: 'not started' for p in PHASES},
            'last_validation': None,
        }, open(st, 'w', encoding='utf-8'), indent=2)

    print(f'workspace: {a.target}  created {created}, kept {skipped} existing')


if __name__ == '__main__':
    sys.exit(main())

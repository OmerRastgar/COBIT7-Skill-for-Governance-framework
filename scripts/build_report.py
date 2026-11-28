#!/usr/bin/env python3
"""Assemble 10-report/final-report.md from the narrative body plus generated tables and appendices.

Usage:
    python build_report.py <workspace>

Inputs
  10-report/report-body.md     narrative written by Claude; may contain tokens:
      {{TBL_FINANCE}}  {{TBL_DISPOSITION}}  {{TBL_RISKS}}  {{TBL_CAPABILITY}}  {{TBL_TRACE}}
Output
  10-report/final-report.md    body with tokens replaced + Appendices A-F
Tables come straight from the registers, so figures in the report always match the repo.
"""
import csv, glob, json, os, re, sys


def rd(p):
    return list(csv.reader(open(p, encoding='utf-8-sig', newline=''))) if os.path.exists(p) else [[]]


def md(rows, cols=None, maxw=140):
    if len(rows) < 2:
        return '_No rows yet._\n'
    h = rows[0]
    idx = list(range(len(h))) if cols is None else cols
    esc = lambda s: s.replace('|', '/').replace(chr(10), ' ')[:maxw]
    out = ['| ' + ' | '.join(esc(h[i]) for i in idx) + ' |', '|' + '---|' * len(idx)]
    for r in rows[1:]:
        r = r + [''] * (len(h) - len(r))
        out.append('| ' + ' | '.join(esc(r[i]) for i in idx) + ' |')
    return chr(10).join(out) + chr(10)


def tbl_finance(ws):
    p = os.path.join(ws, '08-finance', 'finance-results.json')
    if not os.path.exists(p):
        return '_Run calc_finance.py first._' + chr(10)
    d = json.load(open(p, encoding='utf-8'))
    f = lambda x: 'n/a' if x is None else f'{x:,.1f}'
    u = f"{d['currency']} {d['unit']}"
    rows = [['Measure', f'Core ({u})', f'Conservative ({u})'],
            ['Total programme cost', f(d['core']['total_cost']), f(d['conservative']['total_cost'])],
            ['Total benefit', f(d['core']['total_benefit']), f(d['conservative']['total_benefit'])],
            ['ROI (%)', f(d['core']['roi_pct']), f(d['conservative']['roi_pct'])],
            ['Payback (months)', str(d['core']['payback_months']), str(d['conservative']['payback_months'])],
            ['NPV at %.0f%%' % (d['discount_rate'] * 100), f(d['core']['npv']), f(d['conservative']['npv'])]]
    head = (f"Baseline ALE {f(d['baseline_ale'])} ({f(d['baseline_ale_pct_revenue'])}% of revenue); "
            f"residual ALE {f(d['residual_ale'])}; appetite ceiling {f(d['appetite_ceiling'])}." + chr(10) + chr(10))
    return head + md(rows)


def tbl_disposition(ws):
    rows = rd(os.path.join(ws, '03-cobit', 'control-disposition-register.csv'))
    if len(rows) < 2:
        return '_No dispositions yet._' + chr(10)
    cnt = {}
    for r in rows[1:]:
        key = (r[0].strip().upper(), r[3].strip().upper())
        cnt[key] = cnt.get(key, 0) + 1
    out = [['Item type', 'Accepted', 'Partial', 'Not applicable']]
    for t in ('OBJECTIVE', 'CONTROL'):
        out.append([t.title(), str(cnt.get((t, 'ACCEPTED'), 0)), str(cnt.get((t, 'PARTIAL'), 0)), str(cnt.get((t, 'NOT_APPLICABLE'), 0))])
    return md(out) + chr(10) + 'Items marked not applicable:' + chr(10) + chr(10) + md(
        [['Item', 'Name', 'Rationale', 'DEC']] + [[r[1], r[2], r[4], r[9]] for r in rows[1:] if r[3].strip().upper() == 'NOT_APPLICABLE'], maxw=200)


def tbl_risks(ws):
    r = rd(os.path.join(ws, '04-risk', 'risk-register.csv'))
    h = r[0]
    want = ['Risk ID', 'Risk title', 'Inherent Score (1-25)', 'Residual Score (1-25)', 'Quantified financial loss range', 'Risk owner']
    cols = [i for w in want for i, c in enumerate(h) if c.startswith(w.split(' (')[0])][:6]
    return md(r, cols)


def tbl_capability(ws):
    r = rd(os.path.join(ws, '03-cobit', 'capability-practice-ratings.csv'))
    return md(r, [0, 1, 3, 4, 6, 7]) if len(r) > 1 and len(r[0]) >= 8 else md(r)


def tbl_trace(ws):
    return md(rd(os.path.join(ws, '03-cobit', 'traceability-matrix.csv')), None, 40)


TOKENS = {'{{TBL_FINANCE}}': tbl_finance, '{{TBL_DISPOSITION}}': tbl_disposition, '{{TBL_RISKS}}': tbl_risks,
          '{{TBL_CAPABILITY}}': tbl_capability, '{{TBL_TRACE}}': tbl_trace}

CATALOGUE = [
    ('BG', '01-business/business-goals.csv', 1), ('BPR', '01-business/business-process-register.csv', 1),
    ('AST', '02-current-state/infrastructure-asset-register.csv', 2), ('APP', '02-current-state/application-register.csv', 1),
    ('DATA', '02-current-state/data-asset-register.csv', 1), ('TP', '02-current-state/third-party-register.csv', 2),
    ('CTL', '02-current-state/security-control-inventory.csv', 2), ('GAP', '02-current-state/baseline-target-gap-matrix.csv', 2),
    ('ERR', '04-risk/risk-register.csv', 2), ('FND', '03-cobit/findings-register.csv', 1),
    ('EVD', '00-governance/evidence-register.csv', 1), ('INIT', '09-roadmap/transformation-roadmap.csv', 1),
    ('KPI', '06-metrics/kpi-register.csv', 1), ('KRI', '06-metrics/kri-register.csv', 1), ('KCI', '06-metrics/kci-register.csv', 1),
    ('POL', '07-policies-processes/policy-register.csv', 1), ('PROC', '07-policies-processes/process-register.csv', 1),
    ('STK', '05-governance-model/stakeholder-map.csv', 1), ('FIN', '08-finance/budget-data-request.csv', 1),
]


def main():
    ws = sys.argv[1]
    os.chdir(ws)
    bp = '10-report/report-body.md'
    body = open(bp, encoding='utf-8').read() if os.path.exists(bp) else '# Report body not written yet' + chr(10)
    for tok, fn in TOKENS.items():
        body = body.replace(tok, fn('.'))

    a = ['## Appendix A. File index', '', '| Path | Title |', '|---|---|']
    for f in sorted(glob.glob('0*/**/*', recursive=True)):
        f = f.replace(chr(92), '/')
        if not os.path.isfile(f) or f.startswith('00-governance/sample-evidence') or not f.endswith(('.md', '.csv')):
            continue
        title = ''
        if f.endswith('.md'):
            m = re.search(r'^# (.+)$', open(f, encoding='utf-8', errors='ignore').read(), re.M)
            title = m.group(1) if m else ''
        a.append(f'| `{f}` | {title} |')
    b = ['', '## Appendix B. ID catalogue', '', '| ID | Title |', '|---|---|']
    for pfx, path, col in CATALOGUE:
        for r in rd(path)[1:]:
            if r and r[0].strip():
                b.append(f'| {r[0]} | {(r[col] if len(r) > col else "").replace("|", "/")[:100]} |')
    c = ['', '## Appendix C. Decision log', '', md(rd('00-governance/decision-log.csv'), [0, 1, 2, 4, 6], 160)]
    d = ['', '## Appendix D. Traceability matrix', '', md(rd('03-cobit/traceability-matrix.csv'), None, 40)]
    e = ['', '## Appendix E. Capability ratings', '', tbl_capability('.')]
    g = ['', '## Appendix F. Open questions', '', md(rd('00-governance/open-questions-register.csv'), [0, 1, 2, 5, 7], 160)]
    text = body.rstrip() + chr(10) * 2 + chr(10).join(a + b + c + d + e + g)
    open('10-report/final-report.md', 'w', encoding='utf-8').write(text)
    print('wrote 10-report/final-report.md', len(text.split()), 'words')


if __name__ == '__main__':
    main()

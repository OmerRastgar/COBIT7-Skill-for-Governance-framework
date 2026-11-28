#!/usr/bin/env python3
"""Validate a COBIT 7 + TOGAF assessment workspace.

Usage:
    python validate.py <workspace> [--phase N] [--json]

Checks (errors block the report; warnings are advice):
  1. Every ID cited anywhere resolves to a row in its owning register.
  2. Disposition gate: every COBIT objective and every CTL has a valid, justified disposition.
  3. No risk depends only on NOT_APPLICABLE objectives.
  4. Traceability rows have every column filled with resolvable IDs.
  5. The report body contains no meta wording and no unresolved {{tokens}}.
  6. Phase gate counts (minimum rows per register) for the phases up to --phase.
Writes a summary into assessment-state.json.
"""
import csv, glob, json, os, re, sys, datetime

REG = {
    'BG': '01-business/business-goals.csv', 'BPR': '01-business/business-process-register.csv',
    'AST': '02-current-state/infrastructure-asset-register.csv', 'APP': '02-current-state/application-register.csv',
    'DATA': '02-current-state/data-asset-register.csv', 'DTA': '02-current-state/data-asset-register.csv',
    'TP': '02-current-state/third-party-register.csv', 'CTL': '02-current-state/security-control-inventory.csv',
    'GAP': '02-current-state/baseline-target-gap-matrix.csv', 'BIA': '04-risk/bia-data-collection.csv',
    'ERR': '04-risk/risk-register.csv', 'FND': '03-cobit/findings-register.csv',
    'TR': '03-cobit/traceability-matrix.csv', 'EVD': '00-governance/evidence-register.csv',
    'DEC': '00-governance/decision-log.csv', 'FA': '00-governance/facts-assumptions-open-questions.csv',
    'OQ': '00-governance/open-questions-register.csv', 'STK': '05-governance-model/stakeholder-map.csv',
    'RACI': '05-governance-model/raci.csv', 'KPI': '06-metrics/kpi-register.csv',
    'KRI': '06-metrics/kri-register.csv', 'KCI': '06-metrics/kci-register.csv',
    'POL': '07-policies-processes/policy-register.csv', 'PROC': '07-policies-processes/process-register.csv',
    'FIN': '08-finance/budget-data-request.csv', 'INIT': '09-roadmap/transformation-roadmap.csv',
}
ID_RE = re.compile(r'\b(' + '|'.join(sorted(REG, key=len, reverse=True)) + r')-(\d{1,3})\b')
OBJ_RE = re.compile(r'\b(EDM|APO|BAI|DSS|MEA)(\d{2})\b')
# minimum register sizes by phase (gate = phase is "ready" when met)
GATES = {
    1: [('BG', 3), ('BPR', 3)], 2: [('APP', 3), ('AST', 3), ('DATA', 3), ('CTL', 5)],
    3: [('FIN', 3)], 4: [('BIA', 1), ('ERR', 5)], 5: [], 6: [], 7: [('FND', 3), ('INIT', 3), ('GAP', 3)],
    8: [('POL', 3), ('PROC', 3), ('KPI', 3), ('KRI', 3), ('KCI', 3)], 9: [('TR', 3)],
}
BANNED = ['assignment', 'illustrative', 'simulated', 'this template', '{{']


def rd(p):
    with open(p, encoding='utf-8-sig', newline='') as f:
        return list(csv.reader(f))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    ws = args[0]
    phase = 9
    if '--phase' in sys.argv:
        phase = int(sys.argv[sys.argv.index('--phase') + 1])
        args = [a for a in args if a != str(phase)]
    as_json = '--json' in sys.argv
    os.chdir(ws)
    errors, warns = [], []

    rows, ids = {}, {}
    for pfx, path in REG.items():
        if path not in rows:
            rows[path] = rd(path)[1:] if os.path.exists(path) else []
            if not os.path.exists(path):
                warns.append(f'missing register {path}')
        ids[pfx] = {r[0].strip() for r in rows[path] if r and r[0].strip()}
    obj_rows = rd('03-cobit/cobit-objective-register.csv')[1:] if os.path.exists('03-cobit/cobit-objective-register.csv') else []
    objectives = {r[0].strip() for r in obj_rows if r and r[0].strip()}

    # 1. ID resolution (skip the skill's own placeholder rows and appendices that list all IDs)
    unresolved = {}
    for f in glob.glob('**/*', recursive=True):
        f = f.replace(chr(92), '/')
        if not os.path.isfile(f) or not f.endswith(('.md', '.csv')):
            continue
        if f.startswith('00-governance/sample-evidence'):
            continue
        text = open(f, encoding='utf-8-sig', errors='ignore').read()
        if f == '10-report/final-report.md':
            text = text.split('## Appendix A.')[0]
        for m in ID_RE.finditer(text):
            full = m.group(0)
            if full not in ids[m.group(1)]:
                unresolved.setdefault(full, set()).add(f)
    for k, v in sorted(unresolved.items()):
        errors.append(f'unresolved ID {k} cited in {sorted(v)[:3]}')

    # 2. Disposition gate
    disp_p = '03-cobit/control-disposition-register.csv'
    disp = rd(disp_p)[1:] if os.path.exists(disp_p) else []
    by_item = {}
    for r in disp:
        r = (r + [''] * 12)[:12]
        by_item.setdefault(r[1].strip(), []).append(r)
    required = set(objectives) | ids['CTL']
    # The gate applies from phase 5. Before that, undecided items are expected, so report them
    # as one warning instead of one error per item.
    gate_on = phase >= 5
    missing = []
    for item in sorted(required):
        rs = by_item.get(item, [])
        if not rs:
            missing.append(item)
        elif len(rs) > 1:
            errors.append(f'multiple dispositions for {item}')
    if missing:
        if gate_on:
            errors.extend(f'no disposition for {i}' for i in missing)
        else:
            warns.append(f'{len(missing)} items still need a disposition (enforced from phase 5)')
    na_objectives = set()
    # references for ACCEPTED backing
    ref_text = ' '.join(' '.join(r) for p in ('02-current-state/security-control-inventory.csv', '09-roadmap/transformation-roadmap.csv',
                                               '04-risk/risk-register.csv', '03-cobit/traceability-matrix.csv', '07-policies-processes/process-register.csv')
                        if os.path.exists(p) for r in rd(p)[1:])
    for item, rs in by_item.items():
        r = rs[0]
        d = r[3].strip().upper()
        if d not in ('ACCEPTED', 'PARTIAL', 'NOT_APPLICABLE'):
            errors.append(f'{item}: disposition "{r[3]}" is not ACCEPTED / PARTIAL / NOT_APPLICABLE')
            continue
        if d == 'NOT_APPLICABLE':
            na_objectives.add(item)
            for i, label in ((4, 'rationale'), (7, 'decision owner'), (9, 'DEC ID'), (10, 'review date')):
                if not r[i].strip():
                    errors.append(f'{item}: NOT_APPLICABLE needs {label}')
            if r[9].strip() and r[9].strip() not in ids['DEC']:
                errors.append(f'{item}: DEC ID {r[9]} not in decision log')
            if len(r[4].split()) < 6:
                warns.append(f'{item}: NOT_APPLICABLE rationale is very short')
        elif d == 'PARTIAL':
            if not r[4].strip() or not r[5].strip():
                errors.append(f'{item}: PARTIAL needs rationale and scope limit')
        else:
            if not r[4].strip():
                errors.append(f'{item}: ACCEPTED needs rationale')
            backed = bool(re.search(r'\b(CTL|EVD|FND|INIT|ERR)-\d+', r[6])) or item in ref_text
            if not backed:
                errors.append(f'{item}: ACCEPTED but nothing (CTL/EVD/FND/INIT/ERR) is linked to it')

    # 3. risks that rest only on N/A objectives
    if os.path.exists(REG['ERR']):
        h = rd(REG['ERR'])
        col = next((i for i, c in enumerate(h[0]) if 'COBIT' in c), None)
        if col is not None:
            for r in h[1:]:
                objs = {m.group(0) for m in OBJ_RE.finditer(r[col] if len(r) > col else '')}
                if objs and objs <= na_objectives:
                    errors.append(f'{r[0]}: linked only to NOT_APPLICABLE objectives {sorted(objs)}')

    # 4. traceability completeness
    tp = '03-cobit/traceability-matrix.csv'
    if os.path.exists(tp):
        t = rd(tp)
        for r in t[1:]:
            for i, c in enumerate(r[1:12], start=1):
                if not c.strip():
                    errors.append(f'{r[0]}: column "{t[0][i]}" is empty')
            for m in OBJ_RE.finditer(r[4] if len(r) > 4 else ''):
                if m.group(0) not in objectives:
                    errors.append(f'{r[0]}: objective {m.group(0)} not in objective register')

    # 5. report hygiene
    rp = '10-report/final-report.md'
    if os.path.exists(rp):
        body = open(rp, encoding='utf-8').read().split('## Appendix A.')[0].lower()
        for w in BANNED:
            if w in body:
                errors.append(f'report body contains "{w}"')
        if 'note on figures' not in body:
            warns.append('report has no "Note on figures" section')

    # 6. phase gates
    gate_status = {}
    for ph in range(1, phase + 1):
        miss = [f'{p}>={n} (have {len(ids[p])})' for p, n in GATES[ph] if len(ids[p]) < n]
        gate_status[ph] = 'ready' if not miss else 'incomplete: ' + ', '.join(miss)
        if miss and ph <= phase:
            warns.append(f'phase {ph} gate: ' + ', '.join(miss))

    summary = {'errors': len(errors), 'warnings': len(warns), 'dispositions': len(disp),
               'items_requiring_disposition': len(required), 'phase_gates': gate_status,
               'when': datetime.datetime.now().isoformat(timespec='seconds')}
    if os.path.exists('assessment-state.json'):
        s = json.load(open('assessment-state.json', encoding='utf-8'))
        s['last_validation'] = summary
        json.dump(s, open('assessment-state.json', 'w', encoding='utf-8'), indent=2)

    if as_json:
        print(json.dumps({'summary': summary, 'errors': errors, 'warnings': warns}, indent=2))
    else:
        for e in errors:
            print('ERROR  ', e)
        for w in warns:
            print('warning', w)
        print(f"\n{len(errors)} error(s), {len(warns)} warning(s); dispositions {len(disp)}/{len(required)}")
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())

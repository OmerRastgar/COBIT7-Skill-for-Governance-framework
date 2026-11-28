# COBIT 7: working notes

COBIT is ISACA's framework and its text is licensed. This skill carries **structure and
working labels only**, never ISACA wording. Ask the user for access to the licensed COBIT 7
material to confirm names and numbering before the report is final.

## What the skill assumes about COBIT 7

- A governance system is tailored to the enterprise using **design factors**. COBIT 7 adds
  two design factors beyond the earlier edition: organizational health context, and
  information and data management strategies. Confirm against the licensed text.
- Governance and management objectives are organised by domain. This skill uses the
  established objective labels as **working labels** (decision DEC-011 in the reference
  run): EDM (evaluate, direct, monitor), APO (align, plan, organise), BAI (build,
  acquire, implement), DSS (deliver, service, support), MEA (monitor, evaluate, assess).
- Capability is assessed per objective on a 0-5 scale, with practices rated for design and
  operation (see `capability-scale.md`).

## Objective list (40 working labels)

| Domain | Labels |
|---|---|
| Evaluate, Direct, Monitor | EDM01-EDM05 |
| Align, Plan, Organise | APO01-APO14 |
| Build, Acquire, Implement | BAI01-BAI11 |
| Deliver, Service, Support | DSS01-DSS06 |
| Monitor, Evaluate, Assess | MEA01-MEA04 |

`templates/03-cobit/cobit-objective-register.csv` already lists the 40 IDs with names. If the
licensed COBIT 7 changes any ID or name, record a decision (DEC) and update the register;
do not silently rename.

## Tailoring (`03-cobit/design-factor-tailoring.md`)

For each design factor: state the company's value (for example risk profile, compliance
requirements, threat landscape, IT-related issues, size, sourcing model, role of IT,
technology adoption), the source (FA-ID), and its effect on objective priority or target.
The result is the scope tier per objective: `Assess - core`, `Assess - supporting`,
or `Out of scope` (the last must pass the disposition rules).

## Governance system components (`03-cobit/governance-system-components.md`)

Map the company's processes, organisational structures, policies, information flows,
culture, skills and services/infrastructure to the objectives, so that coverage is checked
beyond processes alone.

## Verification checklist for the user

- Objective IDs and names match the licensed COBIT 7 text.
- Capability scale terminology matches.
- Any COBIT 7 objective added or removed versus the working list is reflected in the register.

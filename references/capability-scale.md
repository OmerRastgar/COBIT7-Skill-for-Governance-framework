# Capability and maturity scale

Rate only objectives with disposition `ACCEPTED` or `PARTIAL`. The rating separates what is
written down from what is done, because many companies have one without the other.

## Practice ratings

| Code | Design (is it documented / designed?) | Operation (is it actually performed?) |
|---|---|---|
| N | None | None |
| P | Partly designed | Partly performed |
| L | Largely designed | Largely performed |
| F | Fully designed | Fully performed |
| NE | n/a | Not evidenced: no evidence has been seen, so operation cannot be rated |

Rate operation `NE` rather than guessing. An `NE` is an honest result and becomes an
evidence request (EVD) in `00-governance/evidence-register.csv`.

## Objective level (0-5)

| Level | Meaning |
|---|---|
| 0 | Incomplete: the objective is not achieved |
| 1 | Performed: achieved informally, depends on individuals |
| 2 | Managed: planned, owned, recorded |
| 3 | Established: defined standard process, applied consistently |
| 4 | Predictable: measured and controlled with metrics |
| 5 | Optimising: continuously improved on evidence |

Derive the level from the practice ratings: a level is reached only when its practices are
at least `L` for both design and operation. Document the reasoning in the Rationale column.

## Targets

Set **differentiated** targets. Not every objective needs level 3-4. Choose the target from
risk and goal weight (high appetite pressure and many linked ERR -> higher target). Write
the reason for each target in the objective register.

## Confidence

Give each rating a confidence (High / Medium / Low). With no evidence, confidence is Low.
Gaps between current and target generate findings (FND) and initiatives (INIT).

## Gate

Phase 6 is complete when every in-scope objective has a design rating, an operation rating
(or `NE`), a rationale, a confidence, and a target.

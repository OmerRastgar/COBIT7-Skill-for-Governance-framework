# Intake questionnaires

Ask one phase at a time, in batches of 5-8 questions. After each batch:
1. Record every answer in `00-governance/facts-assumptions-open-questions.csv` with
   Classification = `PROVIDED`, `ESTIMATE` or `ASSUMED`, a source, and a confidence.
2. For anything unanswered, log an open question (OQ) with why it matters, draft a reasoned
   default, label it ASSUMED, and move on. Do not stall the run.
3. Tell the user what the answers unlock and what you still need.

Offer the user three ways to answer each batch: type answers, paste existing documents,
or say "estimate it" (you then derive a range from public or industry data and label it).

## Phase 0: Engagement

- Company legal name, group structure and operating entities
- Sector, products or services, countries and sites
- Purpose of the assessment (course, audit, board paper, certification) and the audience
- Required report structure or word limit, if any
- Which figures are real and which must be estimated; whether the company name may appear
- Currency and financial year

## Phase 1: Business

- Revenue (actual or range), margins, EBITDA, number of employees
- Top 5 strategic goals; owners
- Key business processes (order-to-cash, procure-to-pay, production, R&D, distribution...) with owner and department
- Peak seasons, shift patterns, maximum tolerable disruption per process
- Customers and channels (dealers, e-commerce, distributors, direct)

## Phase 2: Enterprise architecture

- Applications (ERP, CRM, MES, e-commerce, collaboration): hosting, owner, data handled, integrations
- Infrastructure: sites, servers, network, endpoints, plant or OT systems, cloud
- Data assets and classification: customer, financial, IP, personal data; where stored
- Third parties: cloud, managed services, key suppliers, access model, contracts
- Existing security and IT controls (list what the company says it does)
- Backup, continuity and disaster recovery: schedule, offsite copy, last test, RTO/RPO
- IT organisation: team size, roles, outsourced functions

## Phase 3: Finance and appetite

- Annual IT budget (opex, capex) and what it covers
- Past incidents and losses (year, event, cost), insurance, penalties
- Tolerance for loss: who decides, what level is "serious" for the owners
- Cost of downtime per hour or day, if known

## Phase 4: Risk

- Known threats and near misses; audit findings; regulator requirements
- Compliance obligations (data protection, sector rules, cybercrime reporting, tax, health and safety)
- Business impact answers for the top processes (1h / 4h / 8h / 24h / 48h)

## Phase 5: COBIT 7 tailoring and dispositions

- Design factors: size, risk profile, compliance requirements, threat landscape, sourcing model, role of IT, technology adoption, organisational health, data strategy
- Present the proposed NOT_APPLICABLE and PARTIAL items **in one batch with reasons** and ask the user to confirm or reverse each

## Phase 6: Maturity

- Which evidence exists for each ACCEPTED objective (policies, logs, reports, tickets)?
- Who can attest to each practice?
- Missing evidence becomes an evidence request (EVD) and the operation rating is `NE`

## Phase 7-9: Roadmap, policies, report

- Budget envelope and horizon (usually 3 years)
- Preferred sponsor and steering committee membership (roles, not people)
- Constraints: freeze periods, vendor commitments, staffing limits
- Report: audience, length, format (Word, Google Doc, PDF), whether to include a company name

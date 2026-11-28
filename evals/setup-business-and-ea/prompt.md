---
tags: [cobit7-togaf-assessment]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I'm doing a COBIT 7 IT governance assessment for Harbor Freight Logistics, a third-party logistics company. Please set the assessment up and complete the business and enterprise architecture parts using what I tell you below. Flag anything you had to assume.

About the company: 420 employees across 4 warehouses (two near the port, one inland, one cold-chain) plus a head office. Revenue is roughly USD 60 million a year. Main goals: grow cold-chain revenue 20%, keep on-time delivery above 97%, pass customer security audits (two pharma customers require it), and cut IT cost per shipment.

Core processes: inbound receiving, warehouse picking and dispatch, last-mile delivery, customer billing, cold-chain monitoring. Systems: a cloud warehouse management system (SaaS, vendor hosted), Microsoft Dynamics 365 ERP for finance and billing, an in-house transport management system built ten years ago on a Windows server in the head office, IoT temperature sensors reporting to a vendor cloud portal, Microsoft 365 for email and files, and a customer portal. IT team is 9 people; the helpdesk is outsourced. Backups of the head-office server go to a NAS and are copied to cloud weekly, never restore-tested.

Put everything in the folder given in the task context.

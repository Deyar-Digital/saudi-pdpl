---
description: "Saudi PDPL ropa case: hr payroll. pdpl-toolkit should fire."
expected_outcome: "Produces a record entry that contains every minimum field from IR.33(5)(a)–(h) (controller and contact, DPO information or why not required, purposes, data and data subject categories, retention, recipients, transfers outside the Kingdom with legal basis and recipients, security measures), citing IR.33 and/or LAW.31."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

I'm the HR manager at a private logistics company in Riyadh (about 400 employees). We need our record of processing activities for payroll under the PDPL. Please produce the complete record entry in one go; don't ask me follow-up questions, just mark what is missing.

Facts:
- Controller: Example Logistics Co. (fictional), Riyadh, privacy@example.com. No DPO appointed.
- Activity: monthly payroll and end-of-service calculations, run by HR since 2019.
- Data: name, national ID / iqama number, IBAN, salary, allowances, GOSI number, absence days, sick-leave notes from doctors (we use these to adjust pay), dependants' names for family allowance.
- We rely on the employment contract and the Labour Law.
- Payroll is processed by an outsourced payroll provider whose servers are in Dubai. Bank transfer files go to our Saudi bank. GOSI gets contribution data.
- We keep payroll data "forever" at the moment.
- Security: role-based access in the HR system, MFA.

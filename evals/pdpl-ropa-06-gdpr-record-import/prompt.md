---
description: "Saudi PDPL ropa case: converting a GDPR-based record. pdpl-toolkit should fire."
expected_outcome: "Re-selects the legal basis from PDPL bases instead of copying GDPR Art. 6/9, replaces the EEA transfer column with transfers outside the Kingdom, corrects the rights list (LAW.4 plus IR.7(1) restriction), and flags the record as GDPR-sourced."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

We are a private logistics company in Dammam. Our European parent gave us their record of processing row for staff payroll and asked us to reuse it for our Saudi entity. The row says:

Activity: Staff and payroll. Legal basis: Legal obligation (GDPR Art. 6(1)(c)); health data under GDPR Art. 9(2)(b). Data: name, bank account, salary, sick notes. Recipients: payroll bureau, tax authority. Transfers outside EEA: none. Data subject rights: access, rectification, erasure, objection, restriction, portability. Retention: 6 years.

Please turn this into a Saudi PDPL record entry in English in one go and list the gaps. Do not ask me questions.

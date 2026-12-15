---
description: "Saudi PDPL ropa case: clinic sensitive data. pdpl-toolkit should fire."
expected_outcome: "Identifies medical history, X-rays and treatment notes as health data and therefore sensitive data (LAW.1(11), LAW.1(13)) and marks them as sensitive in the entry."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

We run a private dental clinic chain in Jeddah (3 branches, ~25,000 patients). Please draft our record of processing entry for "patient records and treatment" under the PDPL, complete, in one answer. Don't ask questions; list gaps at the end.

- Data: patient name, date of birth, national ID, phone, medical history, X-rays, treatment notes, insurance policy number, payment card last 4 digits.
- Patients include children (with a parent present).
- Sources: the patient or parent at registration; insurance company eligibility checks.
- Recipients: insurance companies, an external dental lab (sends crowns back), our cloud practice-management software (provider says data is hosted "in the region").
- Legal basis: we think legitimate interest is easiest.
- Retention: not defined.

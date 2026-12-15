---
description: "Saudi PDPL dpia case: clinic booking app with measure catalogue and standard risks. pdpl-toolkit should fire."
expected_outcome: "Required assessment (health data, IR.25(1)(a)); protection level 3; measures listed with status including legal-duty measures; standard risk scenarios on availability, integrity and rights; a Considered, not implemented section."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

We are a private chain of dental clinics in Riyadh launching a mobile booking app. Patients register with name, mobile number, national ID, date of birth and a short "reason for visit" free-text box, and can upload previous X-rays. The app is hosted by a cloud provider in the Kingdom; an outsourced developer in Egypt has admin access for support. We already have staff training, a privacy policy, backups and encryption in transit. We considered encrypting the X-ray store at rest but decided against it for cost.

Please draft the impact assessment in English in one go, including the measures with their status and the risk register. Do not ask me questions; list what is missing.

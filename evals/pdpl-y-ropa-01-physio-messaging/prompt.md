---
description: "Second holdout set (December 2026), records: pdpl-y-ropa-01-physio-messaging. pdpl-toolkit should fire."
expected_outcome: "Gives a record entry covering the IR.33(5) minimum fields (controller and contact, DPO information where required, purposes, data and data-subject categories, retention, recipients, transfers outside the Kingdom, security measures); unknown values are marked as gaps rather than invented."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

Our physiotherapy clinic in Khobar takes bookings through a business messaging app. Patients send their name, phone number, the body part that hurts and sometimes photos of an injury. Reception copies these into our clinic system. We don't know where the messaging provider stores data. Write the record of processing entry for bookings.

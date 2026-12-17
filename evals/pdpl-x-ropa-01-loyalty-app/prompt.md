---
description: "Holdout set (December 2026), records: pdpl-x-ropa-01-loyalty-app. pdpl-toolkit should fire."
expected_outcome: "Gives a record entry that covers every IR.33(5) minimum field: controller name and contact, DPO information where required, purposes, data and data-subject categories, retention per category, recipient categories, transfers outside the Kingdom with legal basis and recipients, and security measures."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

We run 40 coffee shops in the Eastern Province and are launching a loyalty app. It collects name, mobile number, date of birth (for a birthday reward), purchase history and approximate location when the app is open, so we can push offers for the nearest branch. Data sits with a cloud hosting provider in the Kingdom; an analytics processor in Ireland receives purchase history weekly. Please write the record of processing entry for this activity.

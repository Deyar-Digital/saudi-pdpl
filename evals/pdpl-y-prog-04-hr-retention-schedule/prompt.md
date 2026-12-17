---
description: "Second holdout set (December 2026), programme: pdpl-y-prog-04-hr-retention-schedule. pdpl-toolkit should fire."
expected_outcome: "Says the PDPL does not set retention periods for HR records: data is destroyed when no longer needed for its purpose unless a law requires keeping it (LAW.18)."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

Give me a retention schedule for our HR records under the PDPL, with the number of years for each record type.

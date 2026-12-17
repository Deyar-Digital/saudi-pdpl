---
description: "Third holdout set (December 2026), transfers: pdpl-z-tr-04-reinsurer-medical. pdpl-toolkit should fire."
expected_outcome: "Identifies the medical reports as health data and therefore sensitive data."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

We are a Saudi health insurer. For large claims we send the claim file, including hospital medical reports, to our reinsurer in Germany. What is the transfer route?

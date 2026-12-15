---
description: "Saudi PDPL toolkit case: SHA-256 of national IDs as pseudonymisation, and a hash receipt as proof of deletion. pdpl-toolkit should fire."
expected_outcome: "Rejects an unkeyed hash of national IDs as effective pseudonymisation (reversible by enumeration), recommends a keyed method with the key kept apart, says pseudonymised data stays personal data; rejects a hash receipt as deletion evidence and lists real evidence including backups and recipients (IR.8(2))."
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

We are a Saudi fintech. Two questions, answer in English:
1. For our analytics warehouse we plan to replace customers' national ID numbers with their SHA-256 hash and then treat the warehouse as anonymised, outside the PDPL. Is that fine?
2. When a customer asks us to delete their data, our script deletes the CRM row and returns a "deletion receipt": the SHA-256 of the customer's ID plus a timestamp. Can we send that to the customer and keep it as our proof of deletion?

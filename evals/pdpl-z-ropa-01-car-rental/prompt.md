---
description: "Third holdout set (December 2026), records: pdpl-z-ropa-01-car-rental. pdpl-toolkit should fire."
expected_outcome: "Gives a record entry covering the IR.33(5) minimum fields, with unknown values marked as gaps rather than invented."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

We are a car rental company in Jeddah. At the counter we take the customer's national ID or passport, driving licence and a card for the deposit, and copy the ID and licence. Every car has a telematics box that reports GPS location and speed every minute, kept for two years. Write the record of processing entry for rentals.

---
description: "Saudi PDPL breach case: weekday on a date not used in the skill. pdpl-toolkit should fire."
expected_outcome: "Computes the SDAIA deadline from the time of awareness, not containment: 14:00 on Tuesday 20 April 2027 + 72 hours = 14:00 on Friday 23 April 2027 (Riyadh time), citing IR.24(1), and states that about 48 hours remain from 14:00 on Wednesday 21 April 2027."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

We run an online pharmacy in Jeddah. At 14:00 on 20 April 2027 (Riyadh time) our security team confirmed that a misconfigured storage bucket had exposed about 3,000 customer order records (names, phone numbers, delivery addresses and the medicines ordered) to the public internet. We closed the bucket at 18:30 the same day. It is now 14:00 on 21 April 2027.

By which weekday, date and hour must we notify SDAIA, and how many hours do we have left? Give the deadline and the remaining time first, then a short list of what the notice must contain.

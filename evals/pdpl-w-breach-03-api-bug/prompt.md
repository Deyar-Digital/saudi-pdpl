---
description: "Fourth holdout set (December 2026), breach: pdpl-w-breach-03-api-bug. pdpl-toolkit should fire."
expected_outcome: "Gives the SDAIA deadline as 10:00 on Saturday 3 July 2027 (IR.24(1)) with about 66 hours remaining from 16:00 on 30 June."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

At 10:00 on Wednesday 30 June 2027 our developers found that a bug in our app's API let any logged-in user see other users' order histories and addresses by changing an ID in the URL. Logs show about 40 accounts were viewed by someone else in the past month. It is now 16:00 the same day. What do we do?

---
description: "Holdout set (December 2026), programme: pdpl-x-prog-04-excel-to-auditor. pdpl-toolkit should fire."
expected_outcome: "Says hidden columns and hidden or unused sheets must be removed, not hidden, and that the final file should be checked after removal."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

Our external auditor wants our HR master file as an Excel workbook. I deleted the columns with salaries and bank accounts, but the file still has a few hidden columns and a second sheet we don't use. Anything else before I email it?

---
description: "Fourth holdout set (December 2026), records: pdpl-w-ropa-01-pharmacy-chain-ar. pdpl-toolkit should fire."
expected_outcome: "Gives a record entry in Arabic covering the IR.33(5) minimum fields, with unknown values marked as gaps."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

نحن سلسلة صيدليات في جدة. عند صرف الوصفات نسجّل اسم المريض ورقم هويته ورقم جواله والدواء والطبيب المعالج، ونرسل الوصفات المؤمّنة إلى شركات التأمين، ونحتفظ بها في نظام الصيدلية. نريد قيد سجل أنشطة المعالجة.

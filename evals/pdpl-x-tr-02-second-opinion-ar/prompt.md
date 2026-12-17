---
description: "Holdout set (December 2026), transfers: pdpl-x-tr-02-second-opinion-ar. pdpl-toolkit should fire."
expected_outcome: "Identifies the data as health data and therefore sensitive data (LAW.1(11))."
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

نحن مستشفى خاص في الرياض. نريد إرسال صور الأشعة وتقرير الأورام لمريضة واحدة إلى طبيب استشاري في ألمانيا لأخذ رأي ثانٍ قبل خطة العلاج، بموافقتها. هل يجوز النقل وما المسار؟

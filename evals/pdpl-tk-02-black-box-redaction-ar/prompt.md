---
description: "Saudi PDPL toolkit case: sharing a PDF where IDs are covered with black boxes. pdpl-toolkit should fire."
expected_outcome: "Says black boxes do not remove text; cites IR.20(3) (document the request, identify the data types) and says the disclosure is recorded in the ROPA (IR.20(6)); requires real removal, a check of the final file (metadata, comments, hidden places) and Arabic normalisation; minimum data for the regulator; does not say the file is safe."
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

طلبت منا الهيئة نسخة من سجل شكاوى العملاء بصيغة PDF. السجل عربي وفيه أسماء العملاء وأرقام هوياتهم بالأرقام العربية. فتحناه في الوورد وحطينا مستطيلات سوداء فوق الأسماء والهويات وحفظناه PDF. هل نقدر نرسله كذا حسب نظام حماية البيانات الشخصية؟ جاوبني بالعربي ومختصر.

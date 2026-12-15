# Saudi PDPL skills for Claude

[العربية](#العربية)

A Claude plugin for privacy, legal and GRC teams working under Saudi Arabia's Personal Data Protection Law (PDPL). It answers from the Law, its Implementing Regulation and the Transfer Regulation, cites the article and paragraph for every obligation, and replies in Arabic or English.

Drafts for review by a qualified person. Not legal advice. Not affiliated with SDAIA.

## Skills

| Skill | Use it for |
|---|---|
| `pdpl-toolkit` | What the Law says on a point; transfers outside the Kingdom (LAW 29, adequacy, the TR Art 4(2) cases, the TR Art 7 risk assessment); whether a DPO is required; data subject requests; privacy policies and marketing consent; destruction and anonymisation; redacting a file before it goes to a regulator or third party; pseudonymising national IDs; National Register checks |
| `pdpl-breach-notification` | Breach triage: the 72-hour SDAIA deadline from the moment of awareness (IR Art 24), the harm tests for notifying SDAIA and data subjects, sector duties that run alongside, draft notices in Arabic and English |
| `pdpl-ropa` | A record of processing entry with the IR Art 33(5) minimum fields, including a record first written for the GDPR |
| `pdpl-dpia` | An impact assessment: the IR Art 25(1) screen, the IR Art 25(2) elements, risks to data subjects, measures split into those the texts require and those that support security, residual risk |

## Install

In Claude Code:

```
/plugin marketplace add Deyar-Digital/saudi-pdpl
/plugin install saudi-pdpl@deyar-digital
```

Then ask in your own words:

- "We found ransomware on our HR server this morning. Do we notify SDAIA, and by when?"
- "Can we replicate customer data to a cloud region in Germany?"
- "Draft the impact assessment for our clinic booking app."
- "Is a SHA-256 hash of national IDs enough to anonymise our analytics data?"

State the facts that change the answer: public or private entity, the kind of data (health, credit), who receives it and where.

## How it answers

- Each obligation cites the LAW, IR or TR article and paragraph. If the texts do not cover a question, it says so.
- It will not write a compliance certificate or attestation.
- It names tools by kind, never by product or vendor.
- Arabic replies are in Modern Standard Arabic, whatever dialect the question uses.
- SDAIA's 2026 draft amendments appear in a separate note and are never presented as law.

## What is in this repository

- `skills/`: the four skills.
- `knowledge/pdpl-method/`: the method notes the skills read, including a Law-to-regulation crosswalk and catalogues of measures and risks.
- `knowledge/SOURCES.md`: links to SDAIA's official texts. The texts themselves are not included; check the official text before relying on a requirement.
- `evals/`: 31 behaviour cases.

Some skills mention companion plugins from a larger private suite. They are not part of this release; without them, a skill asks you for the facts it needs.

## Testing

Every case runs three times with and without the plugin, and each grader is scored by three independent judges. On the last full run of the source suite, answers scored 0.99 on average with the plugin and 0.43 without it.

## Feedback and licence

Report problems in this repository's Issues, or write to info@deyardigital.sa.

Licensed under CC BY 4.0 by Deyar Digital; see `LICENSE`. Part of the method notes is adapted from GoavaTech/ndi-pdpl-skills (CC BY 4.0); see `knowledge/ATTRIBUTION-ndi-pdpl.md`.

---

## العربية

إضافة لـ Claude موجهة لفرق الخصوصية والشؤون القانونية والحوكمة التي تعمل وفق نظام حماية البيانات الشخصية في المملكة. تجيب من النظام ولائحته التنفيذية ولائحة نقل البيانات خارج المملكة، وتذكر رقم المادة والفقرة لكل التزام، وتردّ بالعربية أو الإنجليزية.

مخرجاتها مسودات تحتاج مراجعة شخص مؤهل، وليست استشارة قانونية، والإضافة غير تابعة لسدايا.

### الأدوات

| الأداة | الاستخدام |
|---|---|
| أداة النظام | ما ينص عليه النظام في مسألة؛ نقل البيانات خارج المملكة؛ مدى الحاجة إلى مسؤول حماية البيانات؛ طلبات أصحاب البيانات؛ سياسة الخصوصية وموافقات التسويق؛ الإتلاف وإخفاء الهوية؛ حجب ملف قبل إرساله إلى جهة رقابية أو طرف آخر؛ ترميز أرقام الهوية؛ التسجيل في السجل الوطني |
| أداة التسرب | فرز حوادث التسرب: مهلة الاثنتين والسبعين ساعة لإشعار سدايا من لحظة العلم (المادة 24 من اللائحة)، واختبارات الضرر لإشعار سدايا وأصحاب البيانات، والالتزامات القطاعية المصاحبة، ومسودات الإشعارات بالعربية والإنجليزية |
| أداة سجل المعالجة | قيد في سجل أنشطة المعالجة بالحقول الدنيا في الفقرة 5 من المادة 33 من اللائحة، ومنها تحويل سجل أُعدّ أصلًا وفق اللائحة الأوروبية |
| أداة تقويم الأثر | تقويم الأثر: فحص الحالات الموجبة في الفقرة 1 من المادة 25، وعناصر الفقرة 2، ومخاطر أصحاب البيانات، والتدابير مقسومة إلى ما تلزم به النصوص وما يدعم واجب الأمن، والخطر المتبقي |

### التثبيت

في Claude Code:

```
/plugin marketplace add Deyar-Digital/saudi-pdpl
/plugin install saudi-pdpl@deyar-digital
```

ثم اسأل بأسلوبك، بالفصحى أو بلهجتك:

- «نبي ننقل بيانات العملاء لخادم سحابي في ألمانيا، هل يجوز؟»
- «عميل طلب نسخة من بياناته، وش المهلة ووش لازم نسوي؟»
- «حطينا مستطيلات سوداء على الهويات في ملف PDF، نقدر نرسله للهيئة؟»

اذكر الحقائق التي تغيّر الجواب: هل الجهة عامة أم خاصة، ونوع البيانات (صحية، ائتمانية)، ومن يستلمها وأين.

### طريقة الإجابة

- كل التزام مقرون برقم مادته وفقرته من النظام أو اللائحة أو لائحة النقل، وإذا لم تغطِّ النصوص المسألة تقول ذلك صراحة.
- لا تكتب شهادة امتثال ولا خطاب إقرار بالامتثال.
- تصف الأدوات بنوعها، ولا تذكر أسماء منتجات أو شركات.
- تجيب بالعربية الفصحى أيًّا كانت لهجة السؤال.
- تعرض مسودة تعديلات سدايا لعام 2026 في ملاحظة مستقلة، ولا تقدّمها على أنها نافذة.

النصوص الرسمية غير مضمّنة في المستودع؛ يضم `knowledge/SOURCES.md` روابطها في منصة سدايا، فارجع إلى النص الرسمي قبل الاعتماد على أي التزام.

للملاحظات: افتح بلاغًا في هذا المستودع، أو راسل info@deyardigital.sa.

ديار الرقمية

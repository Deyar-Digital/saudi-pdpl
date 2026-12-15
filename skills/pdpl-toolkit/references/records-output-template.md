# Output template

Read this before writing a record entry (records mode, method step 11). The Hard rules and the closing line rules in `SKILL.md` apply to every part of it.

```markdown
## Record of processing: <activity name>

Controller: <name> · Public entity: <yes/no> · Prepared: <date> · Status: Draft

### Required by law (IR.33(5), LAW.31)
| Field | Entry | Source |
|---|---|---|
| R1 Controller name and contact details | | IR.33(5)(a), LAW.31(1) |
| R2 DPO details (or "not required: reason") | | IR.33(5)(b), IR.32(1) |
| R3 Purposes | | IR.33(5)(c), LAW.31(2) |
| R4 Personal data categories (mark Sensitive / Credit) | | IR.33(5)(d) |
| R5 Data subject categories | | IR.33(5)(d), LAW.31(3) |
| R6 Retention period, per category where possible | | IR.33(5)(e), LAW.31(6) |
| R7 Recipients and categories of recipients | | IR.33(5)(f), LAW.31(4) |
| R8 Transfers outside the Kingdom: description, legal basis, recipients | | IR.33(5)(g), LAW.31(5) |
| R9 Security measures | | IR.33(5)(h) |

### Guidance fields (SDAIA guideline G-ROPA, not law)
| Field | Entry |
|---|---|
| G1 Legal basis for the processing, and evidence | |
| ... (only the G-fields the user answered or that matter here) | |

### Legal basis check
<basis claimed → accepted / rejected / unverified, with article references>

### Flags
- Sensitive data: <yes/no; consequences with articles>
- Impact assessment: <required (trigger, IR.25(1)(x)) / not required by IR.25(1) on the facts given (+ pending-draft note if draft Art. 25 would apply)>
- Processors: <list; IR.17(1) points unverified>

### Transfers to follow up
| Recipient | Country | Data | Purpose claimed | Mechanism claimed | Unverified (LAW.29 / TFR) |

### Keeping this record
Keep this entry while the processing continues and for five years after the activity ends (IR.33(1)); keep it written, accurate and current, and available to SDAIA on request (IR.33(2)–(4)).

### Gaps
1. <field or check> — <what is missing> — <who could answer>

### Pending draft (not in force)
<only if relevant: draft article, reported change, effect; source: law-firm summary of 8 October 2026 (secondary source)>

> Draft for review by a qualified person. Not legal advice and not SDAIA's position. This tool is independent of SDAIA and NDMO and is not affiliated with or endorsed by them.

```

For Arabic output, use the same structure with Arabic headings, and end with:

```markdown
> مسودة تتطلب مراجعة شخص مؤهل. ليست استشارة قانونية ولا تعبّر عن موقف سدايا. هذه الأداة مستقلة عن سدايا ومكتب إدارة البيانات الوطنية، وليست تابعة لهما ولا معتمدة منهما.

```

Take every Arabic heading, label and verdict word from the "Fixed Arabic lines" section of `knowledge/pdpl-method/pdpl-basics.md`.

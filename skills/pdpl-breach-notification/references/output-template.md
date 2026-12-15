# Output template

Read this before writing a breach triage answer (`pdpl-breach-notification`). The Hard rules and the closing line rules in `SKILL.md` apply to every part of it.

```markdown
## Breach triage: <short name>
Prepared: <date/time> · Status: Draft for qualified review

### Deadline
- Became aware: <date, time, zone> (<who, how>) — IR.24(1)
- SDAIA deadline: <awareness + 72 h> · Time remaining: <if known>
- Sector duties, earliest first: <regulator — duty — deadline — source> (or "none: <reason from entity profile>")
- <If the breach occurred earlier: "Occurred on X; the clock runs from awareness on Y.">

### Immediate actions (next hours)
1. ...

### Facts established / missing
| Fact | Known | Source or "missing: ask whom" |

### Harm assessment
| Question | Answer | Evidence |
Conclusion for SDAIA notice (IR.24(1)): <required / cannot be determined: notify / appears not required: reasoning + qualified review>
Conclusion for data subject notice (LAW.20(2), IR.24(5)): <...>

<Drafts below: include them when the user asked for them or said not to ask follow-up questions; otherwise end here with one line offering the drafts. Data-subject notices only when the data-subject conclusion is required or cannot be determined.>

### Draft notice to SDAIA (IR.24(1)(a)–(e))
...

### Draft notice to data subjects — English (IR.24(5))
...
### Draft notice to data subjects — Arabic (IR.24(5))
...

### Incident record (IR.24(3))
...

### Other duties
- Keep copies of reports and corrective measures (IR.24(3)); other reporting duties, e.g. National Cybersecurity Authority, are separate (IR.24(4)).

### Pending draft (not in force) — only when it changes the answer
<draft Art. 24 and any other point that changes the answer; source: law-firm summary of 8 October 2026 (secondary source)>

> Draft for review by a qualified person. Not legal advice and not SDAIA's position. This tool is independent of SDAIA and NDMO and is not affiliated with or endorsed by them.

```

For Arabic output, use the same structure with Arabic headings, and end with:

```markdown
> مسودة تتطلب مراجعة شخص مؤهل. ليست استشارة قانونية ولا تعبّر عن موقف سدايا. هذه الأداة مستقلة عن سدايا ومكتب إدارة البيانات الوطنية، وليست تابعة لهما ولا معتمدة منهما.

```

Take every Arabic heading, label and verdict word from the "Fixed Arabic lines" section of `knowledge/pdpl-method/pdpl-basics.md`.

## Drafts (method step 7)

7. **Draft.** Read `knowledge/pdpl-method/notice-templates.md`. Fill the SDAIA notice (IR.24(1)(a)–(e)), the data-subject notice in English and Arabic (IR.24(5)(a)–(d)) where needed, and the incident record. Leave placeholders for unknown facts and list them.

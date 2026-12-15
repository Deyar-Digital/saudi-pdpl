# Output template

Read this before writing an impact assessment or a refusal-only answer (impact assessment mode). The Hard rules and the closing line rules in `SKILL.md` apply to every part of it.

## Refusal-only answer

When the user asks to confirm that the organisation or a system "is PDPL compliant", or for a compliance or attestation letter (`SKILL.md`, "When not to use"):

For a refusal-only answer use this short structure instead of the full template: (1) the refusal line from `pdpl-basics.md` in the answer's language only; (2) the IR 25(1) trigger screen; (3) what was reviewed and what was not, as an internal list, never worded as a statement for anyone to sign or hand to a third party; (4) open points; (5) the disclaimer.

## Full assessment

```markdown
# Impact assessment: <name>
Controller: <name> · Public entity: <yes/no> · Date: <date> · Status: Draft for review

## Screening (LAW.22, IR.25(1))
| Trigger | Applies? | Reason | Source |
|---|---|---|---|
| T1 Sensitive data | | | IR.25(1)(a) |
| T2 Linking datasets from different sources | | | IR.25(1)(b) |
| T3 People lacking legal capacity, large scale or repeated | | | IR.25(1)(c) |
| T4 Constant monitoring | | | IR.25(1)(c) |
| T5 New or emerging technologies | | | IR.25(1)(c) |
| T6 Automated decisions | | | IR.25(1)(c) |
| T7 Likely serious harm to privacy | | | IR.25(1)(d) |
Result: <Required (T..) / Not required on the facts given — voluntary assessment offered / Cannot be determined: missing facts>

## 1–5. Purpose and legal basis, nature, scope, context, necessity (IR.25(2)(a)–(e))
...
## 6. Risk register (IR.25(2)(f)) — suggested method, not prescribed by the Law or SDAIA
| ID | Risk to data subjects | L | I | Score | Measures | Residual L×I | Band |
## 7–8. Measures and their suitability; residual risk (IR.25(2)(g)–(h), IR.25(4))
...
## 9. Related assessments (IR.16(3), TFR.7)
...
## 10. Distribution (IR.25(3)) and review
## 11. Sign-off
## Open points and missing facts
## Pending draft (not in force)
<only if relevant; source: law-firm summary of 8 October 2026 (secondary source)>

> Draft for review by a qualified person. Not legal advice and not SDAIA's position. This tool is independent of SDAIA and NDMO and is not affiliated with or endorsed by them.

```

For Arabic output, use the same structure with Arabic headings (take the element headings from `knowledge/pdpl-method/dpia-template.md`), and end with:

```markdown
> مسودة تتطلب مراجعة شخص مؤهل. ليست استشارة قانونية ولا تعبّر عن موقف سدايا. هذه الأداة مستقلة عن سدايا ومكتب إدارة البيانات الوطنية، وليست تابعة لهما ولا معتمدة منهما.

```

Take every Arabic heading, label and verdict word from the "Fixed Arabic lines" section of `knowledge/pdpl-method/pdpl-basics.md`.

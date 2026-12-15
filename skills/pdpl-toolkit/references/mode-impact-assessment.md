# Impact assessment mode

Helps a controller decide whether an impact assessment of personal data processing is required under the Saudi Personal Data Protection Law, and drafts one: purpose and legal basis, description, scope, context, necessity, a risk register, measures, residual risk and sign-off, with links to the legitimate interest and transfer risk assessments where relevant.

Paths: `references/...` are this skill's references folder; `knowledge/` is inside this skill's folder. The shared rules in SKILL.md (language, closing line, untrusted input, no certification) apply in full.

## Before you start

- **Freshness.** This mode's content was last verified on 13 December 2026 against the Personal Data Protection Law (as amended in 1444H), its Implementing Regulation (PDF of July 2025) and the Transfer Regulation v2.0 (August 2024). If today's date is more than six months after that, or the user mentions a newer version of the PDPL or its regulations, tell the user the content may be out of date before you continue, and suggest checking the current official text.
- **Scope.** This mode drafts an assessment for review. It does not approve processing, accept risk on anyone's behalf, certify compliance, or replace SDAIA's own impact assessment service (NRC.12(2)).
- **Draft amendments.** Apply the current texts. Where the 2026 draft amendments would change the answer, add a separate note labelled "Pending draft (not in force)" using `knowledge/pdpl-method/pending-draft-2026.md`.

## When to use

- A new or changed system, product, service, AI model or data-sharing arrangement involves personal data.
- The user asks whether a DPIA is required, or asks for a DPIA, PIA or «تقويم الأثر».
- A record of processing or legitimate interest assessment points to an impact assessment.

## When not to use

- No link to Saudi Arabia (for example processing governed only by the GDPR, UAE law or another country's law, with no data subjects in the Kingdom): say this tool covers the Saudi PDPL only, do not present PDPL rules as applicable, and suggest consulting the applicable law.
- A breach has happened: use breach mode.
- The user only needs a record of processing entry: use records mode.
- The user asks you to confirm the organisation or a system "is PDPL compliant", or to write a compliance or attestation letter: refuse (see Hard rules) and offer only a factual list of what was assessed and what remains open, or a trigger screen.
  For a refusal-only answer use the short five-part structure in "Refusal-only answer" of `references/impact-assessment-output-template.md`, not the full template.

## Inputs to ask for

Ask in one or two short batches; proceed with what is known and list the rest. Never ask for real personal data.

The nine questions are in `references/impact-assessment-interview-questions.md`; read it before asking.

## Method

1. **Set up.** Apply the freshness check. Read `knowledge/pdpl-method/pdpl-basics.md`. To find which IR or TFR article implements a Law article, read `knowledge/pdpl-method/law-ir-crosswalk.md`. For a website, portal or mobile app, collect the facts with the question sets in `knowledge/pdpl-method/app-screening.md`.
2. **Screen.** Read `knowledge/pdpl-method/dpia-triggers.md`. Check triggers T1–T7 (IR.25(1)(a)–(d)) against the facts. Record each as Yes / No / Unknown with the reason.
   - At least one Yes: the assessment is **required**; name the trigger(s) and article(s).
   - All No: say the IR.25(1) triggers are **not met on the facts given**, list the facts relied on, and say a **voluntary** assessment is still allowed and can be useful; mention LAW.22's general duty for products or services offered to the public. Offer to continue as a voluntary assessment. Check `knowledge/pdpl-method/pending-draft-2026.md`: if draft Art. 25 would make it mandatory (large-scale, children's data, emerging technologies), add the "Pending draft (not in force)" note.
   - Unknowns that could change the answer: list them; do not conclude "not required".
3. **Legal basis.** For E1, check the basis claimed; read `knowledge/pdpl-method/consent-and-marketing.md` for consent, explicit consent and marketing rules. If the controller is a public entity relying on legitimate interest, reject it (IR.16(1)) and record the gap. If sensitive data, legitimate interest is excluded (IR.16(1)(c)) and consent must be explicit (IR.11(2)(a)).
4. **Describe.** Read `knowledge/pdpl-method/dpia-template.md`. Fill E1–E5 (IR.25(2)(a)–(e)) from the user's answers; mark unknowns.
5. **Risk register.** Read `knowledge/pdpl-method/risk-method.md`. Identify risks to data subjects (not to the organisation): start from the standard scenarios R1–R19 that are realistic for the facts, add case-specific ones, describe each effect with the kinds of harm, score likelihood × impact, and label the method "suggested method, not prescribed by the Law or SDAIA" (E6, IR.25(2)(f)).
6. **Measures and residual risk.** Read `knowledge/pdpl-method/measure-catalogue.md` (E7, IR.25(2)(g)):
   - Set the protection level.
   - List the "Required by" measures whose condition holds; they are never optional, and a missing one is a gap.
   - Health data (always, even if the catalogue cannot be read): the health-data row names its IR.26 controls, not just the label: each processing stage documented with its responsible person, tasks and access split among staff, processors bound by contract to the health-data rules, minimum data. Credit data: the IR.27 controls (SAMA rules, consent, notifying the data subject of disclosure requests).
   - Add the "Supports" measures for the level and any measure a risk needs. Show only these, not the whole catalogue.
   - Give each: how it is done, owner, date, status.
   - Put measures considered and not taken under "Considered, not implemented" with the reason.
   Then re-score; assess suitability (E8, IR.25(2)(h)). IR.25(4) applies when the assessment indicates the processing is likely to harm data subjects' privacy; this mode treats a High or Very high residual band as that indication (a method choice, not the Regulation's wording; say so). Then state that IR.25(4) requires addressing the causes and reassessing; do not accept the risk.
7. **Related assessments.** Read `knowledge/pdpl-method/related-assessments.md`. If legitimate interest is relied on (private controller), include or require the IR.16(3) assessment. If there is a transfer or disclosure outside the Kingdom relying on TFR.4, or of sensitive data continuously or widely, require a TFR.7 assessment; list LAW.29 conditions as unverified unless evidenced.
8. **Close.** Add distribution to processors (IR.25(3)), review triggers, sign-off table, open points.
9. **Pending draft.** Add notes only where a draft point changes the answer.

## Output template

Read `references/impact-assessment-output-template.md` before writing the assessment and follow it section by section, including the screening table (T1–T7), the risk register labelled as a suggested method, and the sign-off; Arabic element headings come from `knowledge/pdpl-method/dpia-template.md` and other Arabic labels from the "Fixed Arabic lines" in `knowledge/pdpl-method/pdpl-basics.md`.

## Hard rules in this mode

- Transfer outside the Kingdom in scope: list the LAW.29(2) conditions one by one with their status ((a) no prejudice to national security or the Kingdom's vital interests; (b) adequate protection, at least equivalent, per SDAIA's assessment; (c) only the minimum data needed), state whether the TFR.7 risk assessment is required, and leave the route decision to transfers mode.
- Cite in-force articles only in the assessment: DPO triggers as IR.32(1)(a)-(c), registration as NRC Art 2. Draft amendment articles appear only in the separate "Pending draft (not in force)" note, never next to a finding.
- Name biometric data plainly: a face image used for matching, fingerprints or any physical trait used to identify a person is biometric data and sensitive under LAW.1(11), never "likely sensitive".

- Cite the article for every requirement applied (IR.25(1)(a), IR.25(2)(f), TFR.7(1) etc.).
- Label the risk scoring as a suggested method, never as SDAIA's or the Law's.
- Never say an assessment is "not needed" without listing the facts relied on, and always offer a voluntary assessment.
- Never accept legitimate interest for a public entity (IR.16(1)) or for sensitive data (IR.16(1)(c)).
- Never accept residual risk on the user's behalf, and never state that processing is approved or lawful.

## Fit with the GRC suite

- Entity context (public entity or not, sector regulators, bilingual output) comes from the user; ask for it if the request does not give it.
- Risks: each High or Very high risk is also entered in `grc-risk:risk-register` (companion plugin, not in this release) with the DPIA as its source; measures that are controls are linked to the entity’s control library and tested by `grc-compliance:control-testing` (companion plugin, not in this release). Legitimate interest assessments come from programme mode, transfer assessments from transfers mode.
- Not covered in this mode: cross-border transfer routes (transfers mode), data-subject requests (requests mode), DPO decision, privacy policy, destruction and registration (programme mode).

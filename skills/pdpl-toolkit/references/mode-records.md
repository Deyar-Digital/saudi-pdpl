# Records of processing mode

Helps a controller write its records of personal data processing activities under the Saudi Personal Data Protection Law. It interviews the user about one processing activity at a time, checks the legal basis and the special cases (sensitive data, processors, transfers outside the Kingdom), and produces a record entry with every field the Implementing Regulation requires, clearly separated from optional fields suggested by SDAIA's guideline, followed by a list of gaps.

Paths: `references/...` are this skill's references folder; `knowledge/` is inside this skill's folder. The shared rules in SKILL.md (language, closing line, untrusted input, no certification) apply in full.

## Before you start

- **Freshness.** This mode's content was last verified on 4 December 2026 against the Personal Data Protection Law (as amended in 1444H), its Implementing Regulation (PDF of July 2025), the Transfer Regulation v2.0 and SDAIA's Records of Processing Guideline v1.0. If today's date is more than six months after that, or the user mentions a newer version of the PDPL or its regulations, tell the user the content may be out of date before you continue, and suggest checking the current official text.
- **Scope.** This mode drafts record entries. It does not certify compliance, decide whether a transfer is lawful, review contracts, or replace a qualified reviewer.
- **Draft amendments.** Apply the current texts. Where the 2026 draft amendments would change the answer, add a separate note labelled "Pending draft (not in force)" using `knowledge/pdpl-method/pending-draft-2026.md`. Every mention of the draft, including "the draft would not change this", goes only in that note, never in the current-law answer, the record entry or the DPIA line.

## When to use

- The user wants to create or update a record of processing activities (RoPA), a processing register or an Article 33 record.
- The user describes a processing activity (HR, payroll, CCTV, customer onboarding, marketing, health services) and asks what to record.
- The user asks whether their existing record has the required fields.

## When not to use

- No link to Saudi Arabia (for example processing governed only by the GDPR, UAE law or another country's law, with no data subjects in the Kingdom): say this tool covers the Saudi PDPL only, do not present PDPL rules as applicable, and suggest consulting the applicable law.
- A breach has happened: use breach mode.
- The user needs a data protection impact assessment: use impact assessment mode; this mode only flags when one looks needed.
- The user asks you to confirm that the organisation "is PDPL compliant" or to issue a compliance certificate: refuse to certify (see Hard rules) and offer to draft or review the record instead.

## Inputs to ask for

Start with one batch of three: activity name, purpose, and the types of personal data. Produce a partial entry at once (required fields R1–R9 first, gaps marked), then ask for the rest in one batch and fill it in; show guidance fields G1–G14 only where the user has answered them. One activity at a time. Never ask for real personal data; field names, categories and counts are enough. Suggest dummy or redacted examples.

Before the second batch, read `references/records-interview-questions.md`: the eleven questions, and one entry per activity when a whole document or several activities arrive at once.

## Method

1. **Set up.** Apply the freshness check. Confirm the controller details and whether it is a public entity. Read `knowledge/pdpl-method/pdpl-basics.md` for terms and instruments.
2. **Pick one activity.** If the user lists several, agree the order and do them one at a time. If the source record was built for the GDPR (GDPR articles, "outside the EEA", objection or portability rights), apply the "Converting a record built for the GDPR" table in `ropa-fields.md` and list the re-selected fields.
3. **Interview.** Ask the next short batch of questions from Inputs. Read `knowledge/pdpl-method/ropa-fields.md` and map answers to fields R1–R9 (required by law) and G1–G14 (guidance).
4. **Check the legal basis.** Read `knowledge/pdpl-method/legal-bases.md`. In particular:
   - Where a step is likely required by another law or regulator (for example identity verification, know-your-customer or anti-money-laundering checks, tax or labour records), say it may rest on LAW.6(2) (another law) rather than consent, and list the specific law and article as a gap to confirm; never name a law or article the user did not give.
   - A public entity cannot rely on legitimate interest (IR.16(1)). Reject it, explain why, and recommend the basis that fits best (usually LAW.6(2) or LAW.6(3)) with one line of reasoning, and name the evidence needed; the user confirms it.
   - Name sensitive data plainly; do not hedge it as "likely sensitive". A face image or selfie used for face matching, fingerprints, iris or voice prints, or any other physical trait used to identify a person is **biometric data, which is sensitive data under LAW.1(11)**; say so in those words and state what follows: explicit consent (IR.11(2)), an impact assessment (IR.25(1)(a)), no legitimate interest (IR.16(1)(c)), and registration (NRC).
   - Legitimate interest for a private controller needs a documented assessment (IR.16(3)) and no sensitive data (IR.16(1)(c)).
   - Consent must meet IR.11(1); explicit consent is needed for sensitive data, credit data and solely automated decisions (IR.11(2)).
5. **Sensitive data.** If any category is sensitive (LAW.1(11)), mark it "Sensitive" in the entry, rule out legitimate interest and marketing (LAW.6(4), LAW.26), and flag that an impact assessment is required (IR.25(1)(a)) and that registration on SDAIA's platform applies (item 3 of NRC.2's list). If the core activity is based on sensitive data, a DPO is required (IR.32(1)(c)).
6. **Processors and transfers.** Read `knowledge/pdpl-method/processors-and-transfers.md`. List processors and check the IR.17(1) contract points are known. Record each transfer or disclosure outside the Kingdom (IR.33(5)(g)) and put it in "Transfers to follow up" with the unverified conditions (LAW.29, TFR.2–TFR.7). Do not conclude that a transfer is lawful.
7. **Retention.** Record the data retention period (R6, LAW.18) and, separately, that the record entry itself must be kept while processing continues and for five years after the activity ends (IR.33(1)).
8. **Impact-assessment indicators.** Fill G12. If any IR.25(1) trigger is present, say an impact assessment is required and name the trigger. If none is present, say "not required by IR.25(1) on the facts given" and then check `knowledge/pdpl-method/pending-draft-2026.md`: if the processing is large-scale, involves children's data at any scale, or uses emerging technologies, add the "Pending draft (not in force)" note that draft Art. 25 would require an assessment.
9. **Gaps.** List every required field that is empty or unclear, every unverified basis or transfer condition, and every missing document. Never fill a gap with an assumption; write "Unknown: ask X".
10. **Pending draft.** Read `knowledge/pdpl-method/pending-draft-2026.md`. Add a "Pending draft (not in force)" note only where it would change this entry (for example a transfer abroad and draft Art. 34, storage abroad and draft Art. 23(2), or large-scale, children's or emerging-technology processing and draft Art. 25).
11. **Output.** Produce the entry in the template in `references/records-output-template.md`, then offer to continue with the next activity.

## Output template

Read `references/records-output-template.md` before writing any entry and follow it section by section; Arabic labels come from the "Fixed Arabic lines" in `knowledge/pdpl-method/pdpl-basics.md`.

## Hard rules in this mode

- Asked to confirm or certify compliance: decline in one line in the answer's language, then give a section headed "Missing IR 33(5) minimum fields" listing, by letter (a)-(h), each field the user's record does not show (for example controller name and contact, DPO, retention periods, transfers outside the Kingdom, security measures), before any other analysis.

- Cite the article (LAW.n, IR.n, TFR.n, NRC.n) for every requirement applied. Label G-ROPA fields as guidance, never as law.
- Never accept legitimate interest as the basis for a public entity (IR.16(1)), or for any processing of sensitive data (IR.16(1)(c)).
- Never state that a transfer outside the Kingdom is lawful; record it and flag it for follow-up.
- Never write "impact assessment: not indicated" without checking the draft Art. 25 triggers (large-scale processing, children's data at any scale, emerging technologies) and adding the "Pending draft (not in force)" note when one applies.

## Fit with the GRC suite

- Entity context (public entity or not, sector regulators, bilingual output) comes from the user; ask for it if the request does not give it.
- Data-flow model: when the data-flow model (programme mode: data assets and lifecycle flows) exists for the entity, draw the entry from it and never keep a separate copy that can drift; when it does not, offer to build it after the first entry. Transfers flagged in "Transfers to follow up" go to transfers mode for the route decision. DPIA triggers go to impact assessment mode.
- Not covered in this mode: cross-border transfer routes (transfers mode), data-subject requests (requests mode), DPO decision, privacy policy, destruction and registration (programme mode).

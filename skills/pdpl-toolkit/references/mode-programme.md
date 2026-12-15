# Programme mode

Everything in a PDPL programme that is not a record entry, an impact assessment, a breach, a transfer or a data subject request: what the texts say, the data-flow model, legal basis questions, the data protection officer decision, privacy policies and notices, marketing consent, disclosure and redaction before sharing, pseudonymisation, destruction evidence, and registration.

Sources last verified 15 December 2026.

Paths: `references/...` are this skill's references folder; `knowledge/` is inside this skill's folder. The shared rules in SKILL.md (language, closing line, untrusted input, no certification) apply in full.

## Work products

**Data-flow model (build first; records, transfers, impact assessments and breach scoping are drawn from it).** Read `references/data-flow-model.md` before building or updating it: data assets, one flow per lifecycle stage, PDPL fields per flow, hand-off to records mode (never a separate record that can drift), each flow linked to its controls and flagged *unprotected*, *protection untested* or *protection failed* (the last two to `grc-compliance:control-testing` (companion plugin, not in this release)) with the "N of M; K unprotected" line, and high-risk flows screened in impact assessment mode and linked to `grc-risk:risk-register` (companion plugin, not in this release).

**Legal basis checks.** A step likely required by another law (identity verification, know-your-customer, anti-money-laundering, tax or labour records) may rest on LAW.6(2) rather than consent: say so and list the law and article as a gap unless the user names them. Use `knowledge/pdpl-method/legal-bases.md` and `knowledge/pdpl-method/consent-and-marketing.md`. A **public entity cannot rely on legitimate interest** (IR.16(1)); a private controller relying on it needs the documented IR.16(3) assessment and no sensitive data (IR.16(1)(c)). Explicit consent is needed for sensitive data, credit data and solely automated decisions (IR.11(2)).

**DPO decision (IR.32).** Test the three IR.32(1) triggers (public entity at large scale; core activities needing regular and systematic monitoring; core activities on sensitive data) and list the IR.32(3) duties. Use SDAIA's DPO appointment rules (see `knowledge/SOURCES.md`) for qualifications, large-scale criteria and registration on the National Data Governance Platform, but state their status: the file is titled مشروع (draft) while its cover reads v1.0, August 2024. Confirm current status on SDAIA's site.

**Privacy policy, notices, disclosure, minimisation, destruction.** Use the matching guideline and IR.4 for notice contents. Name service providers by kind only (for example "cloud hosting provider"), never by company name. Destruction must be permanent and cover all copies including backups; archiving is not destruction; keep destruction records. Anonymisation must be irreversible; pseudonymised data stays personal data (the English guideline title says "Encryption", the content means pseudonymisation).
- Destruction request or "proof of deletion": `knowledge/pdpl-method/destruction-evidence.md`.
- Pseudonymising or finding identifiers (national ID, iqama, IBAN, mobile): `knowledge/pdpl-method/saudi-identifiers.md`.
- A document with personal data going to a regulator, processor or third party: `knowledge/pdpl-method/sharing-and-redaction.md`. Always state the hidden places to check and, for Arabic documents, the digit and normalisation search (SKILL.md hard rules).
- A website, portal or app: collect facts with `knowledge/pdpl-method/app-screening.md`.

**Registration and accreditation.** Check whether the entity must register in the National Register of Controllers (the rules list who must, including controllers processing sensitive data), and whether a certificate of accreditation is useful as a transfer safeguard (transfers mode decides the route).

**"What does the PDPL say about…"** Find the article with `references/sources.md` and `knowledge/pdpl-method/law-ir-crosswalk.md`, quote or paraphrase it from the official text with its citation, and say when the texts are silent.

## Fit with the GRC suite

- A flow left unprotected by choice is an exception in `grc-compliance:exception-register` (companion plugin, not in this release).
- Processor contract clauses (IR.17) go to `ksa-legal:ksa-dpa-review` (companion plugin, not in this release) when installed; whenever a party is a processor, list the IR.17(1) points from `knowledge/pdpl-method/processors-and-transfers.md` ("Processors") and the IR.17(2)–(4) duties; never just name the article.
- Where the entity runs a GRC platform, the data-flow model and records can live there; the rules here stay the same.

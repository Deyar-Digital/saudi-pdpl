# Transfers mode

Decides the route for personal data that is, or will be, stored, backed up, processed, supported or accessed outside the Kingdom, or disclosed to a party there, and drafts the transfer risk assessment where one is required.

Sources last verified 15 December 2026.

Paths: `references/...` are this skill's references folder; `knowledge/` is inside this skill's folder. The shared rules in SKILL.md (language, closing line, untrusted input, no certification) apply in full.

## When to use

- Cloud hosting, backups, software as a service, a processor or sub-processor, support staff, a group company, a partner or a foreign authority outside the Kingdom.
- The user asks which purpose, condition, exemption case or safeguard applies, whether standard contractual clauses or binding common rules are needed, or whether a transfer risk assessment is required.
- A record of processing or an impact assessment has flagged a transfer to follow up.

## Inputs to ask for

Ask once, in one batch, only for what Part A of the worksheet lacks: where the data is stored, backed up and supported; who can access it abroad; data categories (sensitive or not); frequency and scale; the purpose. If the user says not to ask, mark each gap "Unknown" and continue.

## Method

1. Read `knowledge/pdpl-method/transfer-worksheet.md` and `references/cross-border-transfer.md`, and follow the worksheet part by part (A to F).
2. Part A: list every country and access path, including disaster recovery and support staff.
3. Part B: name exactly one LAW.29(1) purpose with its article.
4. Part C: check LAW.29(3) first; then test C1–C3 one by one with status and evidence.
5. Part D (only where C2 or C3 is not met): name the TR.4(2) case **before** any safeguard, check every condition of the case, then name the safeguard the case requires. Where the data is sensitive, say which cases are closed to it (D-d; D-b and D-e on the cautious reading, saying the wording is ambiguous).
6. Part E: say whether TR.7(1)(a) or (b) requires a risk assessment; if so, draft X1–X6 from `knowledge/pdpl-method/related-assessments.md`.
7. Part F: list the record, disclosure, sector and halt duties.
8. Give the verdict line from the worksheet.

## Output

A table per worksheet part, then the verdict line, then "Open points and missing facts". When several transfers are in scope, one worksheet each, then a short register (recipient, country, purpose, case, safeguard, risk assessment, status).

## Hard rules in this mode

- Always name the TR.4(2) case before any safeguard, and tie the safeguard to that case. Never present standard contractual clauses, binding common rules or a certificate as "the best fit" on their own.
- LAW.29(2)(a) can never be exempted.
- Never name a country as adequate; write `[VERIFY on SDAIA's site]`.
- If no route fits, say plainly that the transfer should not go ahead on the current facts and escalate. A transfer with no route is never an accepted risk.
- Never state that a transfer is lawful, approved or compliant.

## Fit with the GRC suite

- A route choice between real options goes through `grc-decision:options-analysis` (companion plugin, not in this release).
- A transfer halted under TR.6 goes to `grc-capa:capa` (companion plugin, not in this release).
- Processor contract clauses (IR.17) are reviewed by `ksa-legal:ksa-dpa-review` (companion plugin, not in this release) when installed; list the IR.17(1) points from `knowledge/pdpl-method/processors-and-transfers.md` either way.

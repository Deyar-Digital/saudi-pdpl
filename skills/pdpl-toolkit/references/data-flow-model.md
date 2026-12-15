# Work product 0: data-flow model

Read this before building or updating the data-flow model (`pdpl-toolkit`, work product 0). The Hard rules in `SKILL.md` apply.

**0. Data-flow model (build first; ROPA, transfers, DPIAs and breach scoping are drawn from it).**
1. List the data assets: what personal data, whose (data-subject categories), where held (systems, locations), sensitive or not, classification, owner.
2. Model each asset's processing over the lifecycle **collect → use or modify → store → transfer or share → disclose → delete or destroy**. One flow per stage that happens; a stage that does not happen is stated, not left blank.
3. Give each flow its PDPL fields: role, purpose, legal basis (`knowledge/pdpl-method/legal-bases.md`), data categories, sensitive (yes/no), data-subject categories, retention and destruction method, recipients, and for transfers the destination, route and transfer risk assessment reference (work product 2).
4. Hand the flows to `pdpl-ropa` for the entries (one per processing activity); never keep a separate ROPA that can drift from the model.
5. **Link each flow to the controls that protect it** (control IDs from the entity's library, e.g. ECC-2:2024 2-7) with each control's last test date and grade. Flag *unprotected* (no linked control), *protection untested* (never tested or overdue) and *protection failed* (last test ineffective or partially effective); send the last two to `grc-compliance:control-testing` (companion plugin, not in this release). Report "N flows with at least one effective, in-date control of M; K unprotected".
6. Screen high-risk flows (sensitive data, large scale, new technology, profiling, monitoring) with `pdpl-dpia` and link them to `grc-risk:risk-register` (companion plugin, not in this release).

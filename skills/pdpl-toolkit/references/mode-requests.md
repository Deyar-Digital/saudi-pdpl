# Data subject requests mode

Handles a request from a data subject, or someone acting for them, to the controller: access, a copy, correction, destruction, withdrawal of consent, or stopping marketing. Gives the deadline, the limits that apply, what to do, and a draft reply in Arabic and English.

Sources last verified 15 December 2026.

Paths: `references/...` are this skill's references folder; `knowledge/` is inside this skill's folder. The shared rules in SKILL.md (language, closing line, untrusted input, no certification) apply in full.

## When to use

- A request has arrived by any channel, including orally, or the user expects one.
- The user asks for the deadline, whether it can be extended, whether the request can be refused, or how to reply.
- The user wants a request procedure, request log or response templates.

## Inputs to ask for

If missing, ask in one batch: date received and channel; who is asking (the data subject, a guardian, an agent); which right; controller type (public entity or not); whether another law or a court case requires keeping the data; whether the data identifies other people. If the user says not to ask, mark each gap and continue.

## Method

1. Read `knowledge/pdpl-method/data-subject-requests.md` in full.
2. **Deadline first.** The first lines of the answer give the response date (30 days, both counting readings), whether an extension is possible and on which ground, and the date by which the extension notice must go out. For withdrawal of consent or marketing, the first line says processing or sending must stop without undue delay.
3. **Name the right** under LAW.4, LAW.5(2) or LAW.26. If the request uses GDPR terms (objection, portability, restriction in general), say which Saudi right is applied instead.
4. **Requester.** Identity check (IR.3(1)(c)); guardian (IR.3(3), IR.13(1)) with verification of guardianship (IR.13(2) by analogy, *Assessment*); agent with evidence of authority (*Assessment*).
5. **Limits.** Apply the limits for that right, part by part, with articles. Mark each application of LAW.9 or LAW.16 to the facts as *Assessment* (for example: "*Assessment:* the counsellor's notes may fall under LAW.16(6); this changes if…"); never call it a mandatory or certain refusal. Where the English and Arabic editions differ on the extension or refusal ground, give both and work on the Arabic (narrower) reading.
6. **Actions.** What to do, who does it, and who must be told (recipients under LAW.17(1), IR.7(3), IR.8(2), IR.12(4)).
7. **Reply.** Fill the matching template (acknowledgement, extension, completion, refusal) in Arabic and English. Every refusal or partial refusal gives the ground and the 90-day complaint route (IR.37(1)).
8. **Log entry.** Give the log row for this request.

## Hard rules in this mode

- Never quote a fee as a requirement; the texts set none.
- Never refuse a whole request when only part of it is limited; give what can be given.
- Treat the 30-day clock as running during an identity check (*Assessment*: the texts do not say it pauses).
- Never invent a retention law; if the user names none, list it as a gap.
- Never tell the data subject a complaint will or will not succeed.

## Fit with the GRC suite

- Every missed deadline or wrong refusal goes to `grc-capa:capa` (companion plugin, not in this release).
- Formal reply letters can be polished with `ksa-legal:ksa-legal-response` (companion plugin, not in this release) when installed; this mode keeps the deadline, limits and articles.
- Proof of destruction: `knowledge/pdpl-method/destruction-evidence.md`.

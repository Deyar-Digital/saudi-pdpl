# Saudi PDPL skills for AI agents

[اقرأ بالعربية](README.ar.md)

An agent skill for privacy, legal and GRC teams working under Saudi Arabia's Personal Data Protection Law (PDPL). It follows the open Agent Skills format, so it works in Claude, Codex, Gemini CLI, GitHub Copilot, Cursor and other agent tools. It answers from the Law, its Implementing Regulation and the Transfer Regulation, cites the article and paragraph for every obligation, and replies in Arabic or English.

Drafts for review by a qualified person. Not legal advice. Not affiliated with SDAIA.

## Modes

One skill, `pdpl-toolkit`, with six modes, plus a small helper, `privacy-intake`, that sends general personal data questions with no law named to the toolkit. You do not pick the mode; describe the situation and the skill picks it.

| Mode | Use it for |
|---|---|
| Records | A record of processing entry with the IR Art 33(5) minimum fields, including a record first written for the GDPR |
| Impact assessment | The IR Art 25(1) screen, the IR Art 25(2) elements, risks to data subjects, measures split into those the texts require and those that support security, residual risk |
| Breach | The 72-hour SDAIA deadline from the moment of awareness (IR Art 24), the harm tests for SDAIA and for data subjects, sector duties that run alongside, draft notices in Arabic and English |
| Transfers | Data hosted, backed up, supported or accessed outside the Kingdom: the LAW 29 purpose and conditions, the TR Art 4(2) case before any safeguard, the TR Art 7 risk assessment, as a worksheet |
| Data subject requests | Access, a copy, correction, deletion, withdrawing consent, stopping marketing: the 30-day deadline, the limits that apply, and replies in Arabic and English |
| Programme | What the texts say; data-flow model; legal basis; DPO; privacy policy; redacting a file before sharing; pseudonymising national IDs; proof of destruction; National Register |

## Install

The skill is the folder `skills/pdpl-toolkit/`. It carries its own method notes, so copy the whole folder. Copy `skills/privacy-intake/` next to it so that general questions with no law named also reach the toolkit.

```
git clone https://github.com/Deyar-Digital/saudi-pdpl.git
```

| Tool | Where to put the folder | Or install with |
|---|---|---|
| Claude Code | `~/.claude/skills/` or the project's `.claude/skills/` | `/plugin marketplace add Deyar-Digital/saudi-pdpl` then `/plugin install saudi-pdpl@deyar-digital` |
| Codex (OpenAI) | `~/.agents/skills/` or the project's `.agents/skills/` | |
| Gemini CLI (Google) | `~/.gemini/skills/` or the project's `.gemini/skills/` | `gemini skills install https://github.com/Deyar-Digital/saudi-pdpl.git --path skills/pdpl-toolkit` (repeat with `--path skills/privacy-intake`) |
| GitHub Copilot | `~/.copilot/skills/` or the project's `.github/skills/` | |
| Cursor | the project's `.cursor/skills/` | |

For example: `cp -r saudi-pdpl/skills/pdpl-toolkit saudi-pdpl/skills/privacy-intake ~/.agents/skills/`. Restart the tool, then check that it lists the skill. Each tool's documentation has the current paths; they change between releases. Tools that read `AGENTS.md` also get the rules in this repository's `AGENTS.md`.

Chat apps that do not load skill folders (a plain web chat, for example) cannot use it this way.

Then ask in your own words:

- "We found ransomware on our HR server this morning. Do we notify SDAIA, and by when?"
- "Can we replicate customer data to a cloud region in Germany?"
- "Draft the impact assessment for our clinic booking app."
- "A customer asked for a copy of all his data. How long do we have?"
- "Is a SHA-256 hash of national IDs enough to anonymise our analytics data?"

State the facts that change the answer: public or private entity, the kind of data (health, credit), who receives it and where.

## How it answers

- Each obligation cites the LAW, IR or TR article and paragraph. If the texts do not cover a question, it says so.
- It will not write a compliance certificate or attestation.
- It names tools by kind, never by product or vendor.
- Arabic replies are in Modern Standard Arabic, whatever dialect the question uses.
- SDAIA's 2026 draft amendments appear in a separate note and are never presented as law.

## What is in this repository

- `skills/privacy-intake/`: the helper that routes general personal data questions to the toolkit.
- `skills/pdpl-toolkit/`: the skill; each mode has its own file under `references/`, and the method notes are under `knowledge/`.
- `skills/pdpl-toolkit/knowledge/pdpl-method/`: the method notes the skills read, including a Law-to-regulation crosswalk, catalogues of measures and risks, the transfer worksheet and the data subject request guide.
- `skills/pdpl-toolkit/knowledge/official-texts/`: the Law, the Implementing Regulation and the Transfer Regulation in English and Arabic, converted from SDAIA's PDFs (the PDFs prevail).
- `skills/pdpl-toolkit/knowledge/SOURCES.md`: links to SDAIA's official PDFs and guidelines. The guidelines are not included.
- `AGENTS.md`: instructions for agent tools that read it.
- `evals/`: 43 behaviour cases, including data subject requests, transfers, sector breaches and documents that carry hidden instructions.
- `scripts/check_release.py`: maintenance checks (source dates, links, file references, eval format).

The skill mentions companion skills from a larger private suite. They are not part of this release; without them, it asks you for the facts it needs.

## Testing

Every case runs three times with and without the skill, and each grader is scored by three independent judges. On the last full run of the source suite before the modes were merged (version 1.7.1), answers scored 0.99 on average with the skill and 0.43 without it. On the first full run of 2.0.0 the score was 0.978 with the skill and 0.423 without; the cases that fell short were fixed in 2.0.1 (see `CHANGELOG.md`).

## Feedback and licence

Report problems in this repository's Issues, or write to info@deyardigital.sa. Security reports: see `SECURITY.md`. Read `DISCLAIMER.md` before relying on an output.

Licensed under CC BY 4.0 by Deyar Digital; see `LICENSE`. Part of the method notes is adapted from GoavaTech/ndi-pdpl-skills (CC BY 4.0); see `skills/pdpl-toolkit/knowledge/ATTRIBUTION-ndi-pdpl.md`.

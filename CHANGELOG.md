# Changelog

All notable changes to this skill. Versions follow the private source suite, so the first public version is 1.7.2.

## 2.0.10 (December 2026)

- Shorter answers to simple questions (about 250 words, more on request), while replies to data subjects stay in Arabic and English.
- A relative, ex-spouse or caller asking for someone's data is treated as a disclosure question, not a rights request.
- The helper skill also starts on questions about backups or company systems in a data centre abroad.
- Replies and notices to data subjects, and the lists the texts require, are always written in full, even in short answers.
- Cameras in toilets or changing rooms are called out as not proportionate; using data for a new purpose and access replies are covered.
- Independent measure: a sixth holdout set of new cases (`pdpl-u-*`), run once without tuning: 14 of 25 at full score; mean 0.842 with the skills, 0.257 without. The skills started in every case. A conflict it found between short answers and written replies was fixed before release.
- Full regression run before release (all cases, three runs each): mean 0.956 with the skills, 0.267 without; the original cases 0.994, no regression. Known issue: answers on transfers and breaches can still be long.

## 2.0.9 (December 2026)

- New helper skill `privacy-intake`: sends general personal data questions that name no law (vendor checks, someone asking for another person's data, exposed data, app bugs) to the toolkit, which answers under the Saudi PDPL. Install it next to `pdpl-toolkit`.
- Adults lacking capacity (dementia, severe mental illness, coma) are covered like children: the guardian acts for them, and a family tie alone does not prove guardianship.
- Shorter answers for yes/no and small-business questions; a risk, measure and residual-risk table whenever an impact assessment is required; data protection officer answers list the duties.
- Independent measure: a fifth holdout set of new cases (`pdpl-v-*` and private NDI cases), about half with no law named, run once without tuning: 14 of 25 at full score; mean 0.869 with the skills, 0.174 without. A repeat run gave 0.906, so differences under about 0.04 are noise. The helper skill fixed the general questions the fourth set missed (13 of 22 at full score, up from 8).

## 2.0.8 (December 2026)

- General rules from the third holdout: legal basis questions with no law named are answered under the Saudi PDPL; extra notice and proportionality for monitoring, new technology, automated decisions and people lacking capacity; guardians for children in every mode; shorter answers when no impact assessment is needed; privacy notices in Arabic and English.
- Independent measure: a fourth holdout set of new cases (`pdpl-w-*` and private NDI cases), written after the fixes and run once without tuning: 10 of 25 at full score; mean 0.844 with the skill, 0.169 without. This set asks general privacy questions with no Saudi context, where the skill did not always start; that gap is the target of the next version.

## 2.0.7 (December 2026)

- General rules from the second holdout: legal basis questions (legitimate interest) with no country named; replies, notices and article contents written out in the answer; CCTV; retention schedules (the PDPL sets no periods); third-party data conditions; documenting every breach.
- Independent measure: a third holdout set of new cases (`pdpl-z-*` and private NDI cases), written after the fixes and run once without tuning: 14 of 25 at full score; mean 0.914 with the skill, 0.219 without. Earlier holdouts on earlier versions: 12 of 25 (0.871) and 12 of 25 (0.878).

## 2.0.6 (December 2026)

- Holdout run of new cases found gaps; fixed in the skill's fixed rules: explicit consent for sensitive and credit data and automated decisions; ID document copies; advertising versus direct marketing; keeping the record of processing; processor contract points written out; breach notice contents by letter; replies to data subjects in Arabic and English.
- Holdout result before the fixes: mean 0.871 with the skill, 0.176 without.
- Advertising rule: the Law's prior consent (Art. 25) applies to existing customers too; the Regulation's narrower wording is shown beside it.
- Independent measure: a second holdout set of new cases (`pdpl-y-*` and private NDI cases), written after the fixes and run once without tuning: 12 of 25 at full score; mean 0.878 with the skill, 0.241 without. Its gaps are left for the next version so the set stays a clean measure.

## 2.0.5 (December 2026)

- Breach deadline: when no current time is given, the answer gives the deadline only and says the remaining time needs the current time. It never counts from containment.
- Eval: pdpl-breach-06 checks this. The 2.0.4 rerun of breach-06 and the new breach-12 both scored 1.00.
- Eval: 22 new holdout cases (`pdpl-x-*`) with facts and dates the skill has not seen; the earlier cases stay as the regression set.

## 2.0.4 (December 2026)

### Fixed
- Breach deadlines: a weekday is written only after working it out from the date, and the time left is counted from the time you give as now.
- Transfers: the purposes in LAW Art 29(1) and TR Art 2 are always stated, and transfers or access from abroad go in the record of processing.
- When a question does not say which country's law applies, the skill assumes the Saudi PDPL, says so and answers in full before asking anything.
- Requests from a guardian: the skill states that a legal guardian exercises the rights of a data subject who lacks capacity.

### Testing
- Full run of 2.0.3 (62 cases in the source suite): 0.980 with the skill, 0.426 without.
- New eval case pdpl-breach-12 checks the weekday of the breach deadline on a date that the skill's own example does not use.

## 2.0.3 (December 2026)

### Added
- The official texts of the Law, the Implementing Regulation and the Transfer Regulation, in English and Arabic, in `skills/pdpl-toolkit/knowledge/official-texts/` (converted from SDAIA's PDFs; the PDFs prevail). The skill now quotes from them. SDAIA's guidelines stay as links.

### Fixed
- Withdrawing consent: processing that relies on consent stops without undue delay (IR Art 12(3)), separately from the rules for stopping messages.
- Transfers: the English and Arabic texts differ on sensitive data in the limited-transfer case (TR Art 4(2)(b)); both readings are given and the Arabic one used. The research case (4(2)(e)) excludes sensitive data under both routes.
- The Arabic text of LAW Art 29(3) covers an infectious disease; both readings are given.
- Advertising and awareness messages: the Law requires prior consent with no prior-interaction exception (LAW Art 25, against IR Art 28(1)); sending stops immediately and free of charge on request (IR Art 28(3)).
- Sector breach duties: insurers now fall under the Insurance Authority; media rules never delay the notice to data subjects.

### Changed
- Each obligation is tagged as binding text, SDAIA guidance, method, or texts silent.
- References to companion tools that are not in this release were removed.

## 2.0.1 (December 2026)

### Fixed
- Requests about another country's law always point to that law and a qualified adviser there, instead of explaining the foreign law from memory.
- The skill never states that a country is or is not adequate for transfers; the TR Art 4(2) cases are listed in `SKILL.md` so they hold if the worksheet cannot be read.
- Applying an access or retention limit to the user's facts is always marked as an assessment.
- Breach: information not available within 72 hours is provided later with the reasons for the delay (IR Art 24(2)).

### Testing
- Full run of 2.0.0 (62 cases in the source suite, three runs each, three judges): 0.978 with the skill, 0.423 without. The ten cases that fell short were fixed and rerun on 2.0.1: all at 1.00 except one out-of-scope case whose grader was then corrected.

## 2.0.0 (December 2026)

### Changed
- The four skills are now one skill, `pdpl-toolkit`, with six modes: records, impact assessment, breach, transfers, data subject requests, programme. The skill picks the mode from the request. If you called `pdpl-ropa`, `pdpl-dpia` or `pdpl-breach-notification` by name, call `pdpl-toolkit` instead.

### Added
- Data subject requests mode: rights under LAW Art 4, the 30-day deadline and extension (IR Art 3), limits by right, the difference between the English and Arabic editions of IR Art 3, replies in Arabic and English, a request log.
- Transfers mode with a worksheet: the LAW Art 29 purpose and conditions, the TR Art 4(2) case before any safeguard, the TR Art 7 risk assessment, the duties that keep a transfer lawful.
- Twelve behaviour cases: data subject requests (guardian, employee under investigation, repeated deletion, retention by another law, out-of-scope request, stop marketing), transfers (group headquarters abroad, genetic research, remote support from abroad, one-off transfer), a hospital breach with no sector rule, and documents carrying instructions aimed at the assistant.
- `README.ar.md`, `AGENTS.md`, `SECURITY.md`, `DISCLAIMER.md`, `scripts/check_release.py`.
- Works in any tool that reads the open Agent Skills format: the skill folder is self-contained (method notes moved into `skills/pdpl-toolkit/knowledge/`) and the README gives install paths for Claude Code, Codex, Gemini CLI, GitHub Copilot and Cursor.

### Testing
- See 2.0.1.

## 1.7.2 (December 2026)

- First public release: four PDPL skills, method notes, 31 behaviour cases, links to SDAIA's official texts instead of the texts.

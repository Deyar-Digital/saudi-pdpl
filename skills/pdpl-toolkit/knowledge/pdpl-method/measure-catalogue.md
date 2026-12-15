# Measure catalogue for impact assessments (suggested method)

Sources: Personal Data Protection Law (LAW), Arts. 4, 5, 6, 8, 11–14, 17–21, 23–26, 29, 31, 41; Implementing Regulation of the PDPL (IR), PDF of July 2025, Arts. 3–12, 16, 17, 19, 22–30, 33; Regulation on Personal Data Transfer outside the Kingdom (TFR) v2.0, Arts. 4, 7.

Written for this plugin (December 2026) in its own words. The idea of a catalogue of measures with minimum sets per protection level is common DPIA practice; no third-party catalogue text is reproduced here. **Label every use as "suggested method, not prescribed by the Law or SDAIA".**

## Two kinds of measure

- **Required by**: the Law or a regulation names the duty. These apply at every level whenever the condition holds (for example "a processor is used"). They are never optional.
- **Supports**: the measure is one way to meet the general security duty (LAW.19, IR.23). IR.23 requires "necessary" measures and the National Cybersecurity Authority controls where they bind the controller, or recognised good practice otherwise (IR.23(b)); it does not name these specific measures. Which "Supports" measures are needed depends on the risks in the register and on NCA or sector controls. The protection level below is a suggested starting set for them, not law.

## How to use

1. Pick the protection level for the processing (table below).
2. In the measures section (E7, IR.25(2)(g)) show only: every "Required by" measure whose condition holds, the "Supports" measures at or below the chosen level, and any further measure a risk in the register needs. Do not paste the whole catalogue; refer to it.
3. For each measure record how it is done, owner, date and status.
4. Measures considered and not taken go in "Considered, not implemented" with the reason. A "Required by" measure cannot go there; if it is missing, it is a gap.

Status values: Unclear · Recommended · Planned · In progress · Implemented · Rejected (with reason). Arabic: غير واضح · موصى به · مخطط · قيد التنفيذ · منفذ · مرفوض (مع السبب). A measure marked Implemented without evidence is recorded as "Implemented (not evidenced)" and counted as Planned when re-scoring residual risk.

## Protection levels (for "Supports" measures)

| Level | Use when | Arabic label |
|---|---|---|
| 1 Basic | No sensitive or credit data; few data subjects; no new technology; no transfer outside the Kingdom | المستوى 1: أساسي |
| 2 Elevated | Identity, financial or contact data about many people (for example a customer base); employees' data; processors with access; credit data | المستوى 2: مرتفع |
| 3 High | Any IR.25(1) trigger: sensitive data, linking datasets, people lacking capacity at scale, constant monitoring, new technology, automated decisions, or processing likely to cause serious harm (IR.25(1)(d)); or transfer outside the Kingdom | المستوى 3: عالٍ |

## Required by the texts (all levels, when the condition holds)

| ID | Measure | What it does | Required by | Condition |
|---|---|---|---|---|
| O1 | Privacy policy before collection | States purpose, data, means of collection, processing, storage and destruction, and the data subject's rights | LAW.12 | Always |
| O2 | Notice at the point of collection | Legal basis, purpose, mandatory and optional fields, who collects, recipients and any transfer abroad, consequences of not providing, rights | LAW.13, IR.4 | Data collected directly |
| O3 | Record of processing kept current | The activity is in the record and updated on change | LAW.31, IR.33 | Always |
| O4 | Request handling process | Named owner and steps for access, copy, correction and destruction requests within 30 days | LAW.4, LAW.21, IR.3–IR.8 | Always |
| O7 | Confidentiality duty for everyone with access | Duty that survives the end of the job or contract | LAW.41 | Always |
| O8 | Retention periods and destruction | Each category has a period and a trigger to destroy or anonymise | LAW.18, IR.8 | Always |
| O9 | Processor contract | Guarantees and IR.17(1) contract points, instructions, periodic assessment, sub-processor terms | LAW.8, IR.17(1)–(5) | A processor is used |
| O10 | Breach reporting route | Staff know how to report; the 72-hour clock and the decision owner are set | LAW.20, IR.24 | Always |
| O11 | Consent records and withdrawal | Consent is recorded, provable and can be withdrawn | LAW.5, IR.11, IR.12 | Consent is the basis |
| O12 | Legitimate interest assessment | Documented assessment before relying on legitimate interest | LAW.6(4), IR.16(3) | Legitimate interest relied on (private controller, no sensitive data) |
| O14 | Accuracy checks before use | Steps to verify accuracy, completeness and timeliness | LAW.14 | Always |
| O15 | Notify earlier recipients of corrections | Corrections are passed to everyone the data was disclosed to | LAW.17, IR.7(3), IR.22 | Data is disclosed |
| O21 | Transfer conditions and risk assessment | LAW.29 conditions, safeguards and the TFR.7 assessment where required | LAW.29, TFR.4, TFR.7 | Transfer or disclosure outside the Kingdom |
| O23a | Opt-out of advertising and marketing | People can stop advertising, awareness and direct marketing messages | LAW.25, LAW.26, IR.28, IR.29 | Such messages are sent |
| O25 | Collect only needed fields | No "nice to have" fields | LAW.11, IR.19 | Always |
| O26 | Health data controls | Sector rules (health regulators, health insurance) applied; PDPL rules in internal policies; tasks and access split to avoid overlap; every processing stage documented with its responsible person; processor contracts bind processors to these rules; minimum data | LAW.23, IR.26(1)–(6) | Health data is processed |
| O27 | Credit data controls | SAMA and other relevant rules applied; consent obtained and the data subject notified of any disclosure request, under the Credit Information Law | LAW.24, IR.27 | Credit data is processed |

## Supports the security duty (LAW.19, IR.23): organisational

| ID | Measure | What it does | Suggested from level |
|---|---|---|---|
| O5 | Need-to-know access rules | Who may see which data, approved and reviewed | 1 |
| O6 | User training on the system | Staff use it without errors that harm data subjects | 1 |
| O13 | Written directive on correct use | Binding rules on permitted uses, to deter misuse by insiders | 2 |
| O16 | Responsibilities documented | Who decides, who operates, who escalates (required for health data: see O26) | 2 |
| O17 | Periodic privacy review or audit | Repeat the check after changes and at set intervals | 2 |
| O18 | Information security management system | Security is reviewed and improved on a cycle | 2 |
| O19 | Awareness reminders | Refreshers on handling personal data | 2 |
| O23b | Choice to limit non-essential processing | Let people switch off processing not needed for the service | 2 |
| O24 | Continuity plan | Keep the service running, or a manual workaround, during outages | 2 |
| O20 | Pilot or test before go-live | Find harmful effects before full roll-out | 3 |
| O22 | Ask data subjects or their representatives | Gather views of the people affected | 3 |

## Supports the security duty (LAW.19, IR.23): technical

| ID | Measure | What it does | Suggested from level |
|---|---|---|---|
| TM1 | Personal user accounts and authentication | No shared accounts; every access tied to a person | 1 |
| TM2 | Access control in the system | Enforces the need-to-know rules (O5) | 1 |
| TM3 | Physical access control | Premises and equipment are restricted | 1 |
| TM4 | Encryption in transit | Transfers over networks are encrypted (LAW.19 mentions protection during transfer) | 1 |
| TM5 | Basic audit trail | Who entered, changed or disclosed data and when | 1 |
| TM6 | Backups, tested | Regular backups with restore tests | 1 |
| TM7 | Deletion or anonymisation function | The system can destroy or anonymise data (supports O8; IR.9 sets how to anonymise) | 1 |
| TM9 | Patch management | Known critical flaws are fixed quickly | 1 |
| TM10 | Malware protection | Detection and removal on systems holding the data | 1 |
| TM11 | Multi-factor authentication for remote and privileged access | Stolen passwords alone do not give access | 2 |
| TM12 | Encryption at rest | Stored data is unreadable without the keys | 2 |
| TM13 | Encryption of laptops and removable media | Lost devices do not expose data | 2 |
| TM14 | Search and export restrictions | Limit bulk export and wide queries | 2 |
| TM15 | Periodic log review | Logs are checked for misuse on a schedule | 2 |
| TM16 | Retrieval of one person's data | All data about a person can be found for requests (supports O4) | 2 |
| TM17 | Off-site backup copy | A backup survives the loss of the main site | 2 |
| TM18 | Pseudonymisation or masking | Users see coded or masked values unless they need the identity; keyed tokens with the key kept apart (`saudi-identifiers.md`); for research, IR.30 sets its own rules | 3 |
| TM19 | Extended audit trail kept apart | Also logs reading and deletion; kept separately | 3 |
| TM20 | Time-limited privileged access | Admin rights granted per task and expire | 3 |
| TM21 | Keys under the controller's control | The controller, not the provider, controls decryption | 3 |
| TM22 | Security testing | Penetration or vulnerability testing | 3 |
| TM23 | Offline or isolated backups | Attackers inside the network cannot destroy them | 3 |
| TM24 | Anonymisation before secondary use | Statistics or analytics use anonymised data where possible (IR.9 sets how) | 3 |
| TM25 | Real-time alerting on unusual access | Unusual patterns trigger an alert | 3 |
| TM26 | No free-text fields for personal details | Avoid fields where users record data that should not be captured (supports O25) | 3 |

## Notes

- Name controls by kind, not by product or provider.
- Sector rules (SAMA, CMA, NCA ECC, CST) may require more; this catalogue does not replace them.

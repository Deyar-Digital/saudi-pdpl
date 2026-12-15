# Risk register method (the adapted suggestion)

Sources: Implementing Regulation of the PDPL (PDF of July 2025), Art. 25(2)(f)–(h) and 25(4) (EN pp. 17–18, AR p. 15).
Paraphrased by the source project; not SDAIA's text.

**Label every use of this method as "suggested method, not prescribed by the Law or SDAIA".** (The method is written by the source project; do not name the source project in the output body.) IR.25(2)(f) requires the assessment to consider the severity (material and moral) and likelihood of negative effects on data subjects, including psychological, social, physical or financial effects. It does not prescribe a scale or a formula. The scales below are one way to meet that requirement; the user may use their organisation's own risk method instead.

## Scales

Likelihood (L)
| Score | Label | Guide |
|---|---|---|
| 1 | Rare | Would need several unlikely events together |
| 2 | Unlikely | Could happen, no history or signs |
| 3 | Possible | Has happened in similar settings |
| 4 | Likely | Expected to happen at some point |
| 5 | Almost certain | Expected during the life of the processing |

Impact (I) on data subjects
| Score | Label | Guide (consider psychological, social, physical, financial; IR.25(2)(f)) |
|---|---|---|
| 1 | Minimal | Minor inconvenience, easily overcome |
| 2 | Limited | Some inconvenience or cost, overcome with little difficulty |
| 3 | Significant | Real difficulty, cost, distress or loss of opportunity |
| 4 | Severe | Serious and lasting effects, discrimination, financial loss, health effects |
| 5 | Critical | Irreversible effects, physical danger, inability to access essential services |

Score = L × I (1–25). Bands: 1–4 Low; 5–9 Medium; 10–16 High; 20–25 Very high.

## Register columns

| ID | Risk to data subjects (source → event → effect) | Data subjects affected | L | I | Score / band | Existing controls | New measures (owner, date) | Residual L | Residual I | Residual score / band | Accept? (who) |

## Typical risk sources to prompt for

- Excessive collection or retention beyond purpose (LAW.11, LAW.18).
- Use for a new purpose without basis (LAW.10, IR.18).
- Unauthorised access, breach, loss (LAW.19, IR.23).
- Inaccurate data leading to wrong decisions (LAW.14).
- Automated decisions without human review or explanation (IR.11(2)(c), IR.25(1)(c)).
- Linking datasets that reveal more than each alone (IR.25(1)(b)).
- Disclosure to processors or third parties, and transfers outside the Kingdom (LAW.8, LAW.29).
- Data subjects unable to exercise their rights (LAW.4, IR.3).
- Monitoring that changes behaviour or chills expression (IR.25(1)(c)).
- Special vulnerability: minors, patients, employees (IR.25(1)(c), LAW.1(11)).

## Standard risk scenarios (suggested method)

Written for this plugin in its own words. Each row is a cause and its effect on data subjects. Use them as a starting list: keep the ones that are realistic for this processing, adapt the wording to the facts, and add case-specific risks (for example a matching model that wrongly rejects a genuine person). Measure IDs refer to `measure-catalogue.md`.

| ID | Scenario (cause → effect on data subjects) | Typical measures | Basis |
|---|---|---|---|
| R1 | An outsider gets the data through an attack or an error and misuses it (fraud, identity theft, extortion) | TM1, TM2, TM4, TM11, TM12, TM5 | LAW.19, IR.23 |
| R2 | A staff member or processor employee without need to know sees or takes the data and misuses it | O5, O7, O13, TM2, TM14, TM15 | LAW.19, LAW.41, IR.17 |
| R3 | Data is lost or deleted by mistake, and people lose a service, a record or a benefit | TM6, TM17, O6 | LAW.19, IR.23 |
| R4 | An attacker deletes or encrypts the data (ransomware), and people lose a service or their records | TM6, TM23, TM9, TM10 | LAW.19, IR.23 |
| R5 | The system is unavailable for a long time, and people cannot get a service that depends on it | TM6, O24 | IR.23 |
| R6 | An outsider changes the data unnoticed, and decisions about people are wrong | TM1, TM5, TM15, TM25 | LAW.19, IR.23 |
| R7 | An insider changes the data unnoticed, and decisions about people are wrong | O5, TM5, TM19, TM15 | LAW.19, IR.23 |
| R8 | Data is out of date, incomplete or wrong through a system or process error, unnoticed, and people are treated on wrong data | O14, O15 | LAW.14, LAW.17, IR.22 |
| R9 | People do not know their data is collected or how it is used, and lose trust or cannot object or ask | O1, O2 | LAW.12, LAW.13, IR.4 |
| R10 | The controller uses the data for a purpose people were not told about | O1, O3, O16 | LAW.10, LAW.11, IR.18 |
| R11 | A processor or recipient uses the data for its own purposes | O9, TM21 | LAW.8, IR.17 |
| R12 | A person's access or copy request cannot be met (data cannot be found or extracted) | O4, TM16 | LAW.4, LAW.21, IR.3, IR.5, IR.6 |
| R13 | A person's correction request cannot be met, so wrong data keeps being used | O4, TM16, O15 | LAW.4(4), LAW.17, IR.7, IR.22 |
| R14 | A person's destruction request cannot be met where it should be | O4, TM7 | LAW.4(5), LAW.18, IR.8 |
| R15 | Data no longer needed is kept and later leaks or is misused | O8, TM7 | LAW.18, IR.8 |
| R16 | Errors or gaps in processing cause people financial loss (wrong charges, missed payments) | O6, O14, O20 | LAW.14 |
| R17 | Errors or gaps in processing wrongly deny people a service or benefit | O20, O14, human review of automated decisions | LAW.14, IR.25(1)(c) |
| R18 | Data reaches a party outside the Kingdom (hosting, support access, onward transfer) without the LAW.29 conditions | O21, TM21 | LAW.29, TFR.4, TFR.5, TFR.7 |
| R19 | Combining datasets reveals more about people than each set alone (profiling) | O25, TM18, TM24 | LAW.11, IR.25(1)(b) |

## Kinds of harm to prompt for (IR.25(2)(f))

IR.25(2)(f) asks for psychological, social, physical and financial effects. When describing the effect of a scenario, check each:

| Kind | Examples |
|---|---|
| Physical | Danger to health or safety; stalking; violence |
| Psychological | Distress, anxiety, feeling watched, loss of control over one's data |
| Financial | Fraud, identity theft, misuse of payment data, loss of a benefit or credit, costs of recovery, extortion |
| Social and professional | Damage to reputation, discrimination, exclusion from services, effects on hiring or promotion, giving up a right for fear of consequences |

## Gross and residual risk

This method scores before and after measures. An organisation may instead score only the residual risk, after all existing and planned measures are listed; that is simpler and avoids debate about what the "before" state was. Either is acceptable; say which is used. IR.25(2)(h) is satisfied either way only if the suitability of the measures is explained.

## Residual risk

- Re-score after measures (IR.25(2)(h) asks whether the measures are suitable).
- If any residual risk is High or Very high, say that the processing may harm data subjects' privacy and that IR.25(4) requires addressing the causes and reassessing. Do not "accept" it on the user's behalf.
- Acceptance of Medium or Low residual risk is a decision for the accountable person named in the sign-off, not for this skill.

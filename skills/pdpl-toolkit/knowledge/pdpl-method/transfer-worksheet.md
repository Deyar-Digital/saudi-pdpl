# Transfer worksheet

Sources: Personal Data Protection Law, Arts. 1(8), 1(11), 29 and 30(1); Regulation on Personal Data Transfer outside the Kingdom v2.0 (August 2024), Arts. 2–7; Implementing Regulation of the PDPL (PDF of July 2025), Arts. 17, 20(6) and 33(5)(g).
Written for this plugin from the texts above; not SDAIA's text. The worksheet layout is a suggested method. TR.n here is the same instrument other method files cite as TFR.n.

Fill one worksheet per transfer or disclosure (one recipient, one purpose). Every row gets a status: **Met (evidence)**, **Not met**, **Unknown: ask …**. A row never becomes "Met" on the user's say-so alone; record what the evidence is.

## Part A: Is there a transfer or disclosure?

| # | Question | Notes |
|---|---|---|
| A1 | Where is the data stored, backed up, processed and supported? List every country, including disaster-recovery sites and support teams. | A cloud region in the Kingdom with support staff abroad who can access the data is still a question for A3. |
| A2 | Who receives or can access it abroad: a processor, sub-processor, group company, partner, foreign authority? | Processor contract points: IR.17(1). Onward transfers stay subject to the Law (TR.5). |
| A3 | Does remote access from abroad count? | Disclosure means enabling anyone other than the controller or processor to access the data (LAW.1(8)). Whether a given remote access is a transfer or disclosure is for qualified review: record it and continue the worksheet. |
| A4 | Data categories, and is any of it sensitive (LAW.1(11)) or credit data? | Sensitive data changes Parts D and E. |
| A5 | Frequency and scale: one-off, limited period, continuous, widespread; how many data subjects? | Decides TR.4(2)(b) and TR.7(1)(b). |

## Part B: Purpose (LAW.29(1), TR.2)

Exactly one purpose must fit. Name it.

| Code | Purpose | Source |
|---|---|---|
| P1 | Performing an obligation under an agreement to which the Kingdom is a party | LAW.29(1)(a) |
| P2 | Serving the interests of the Kingdom | LAW.29(1)(b) |
| P3 | Performing an obligation to which the data subject is a party | LAW.29(1)(c) |
| P4 | Central processing operations that enable the controller's activities | LAW.29(1)(d), TR.2(1) |
| P5 | Providing a service or benefit to the data subject | LAW.29(1)(d), TR.2(2) |
| P6 | Scientific research and studies | LAW.29(1)(d), TR.2(3) |

If no purpose fits, stop: the transfer should not go ahead on the current facts.

## Part C: Conditions (LAW.29(2)) and the extreme-necessity case (LAW.29(3))

First check LAW.29(3): extreme necessity to preserve the data subject's life or vital interests, or to prevent, examine or treat disease. The Arabic edition reads «الوقاية من عدوى مرضية أو فحصها أو معالجتها» (an infectious disease), narrower than the English "disease": give both readings and work on the Arabic one. If it applies, paragraph (2) does not, and Parts C–D fall away; record the evidence of necessity, still check TR.7(1)(b) in Part E (sensitive data sent continuously or widely, such as health data for treatment), and keep Part F. Do not stretch it to routine healthcare administration.

Otherwise test each condition:

| Code | Condition | Can TR.4 exempt it? |
|---|---|---|
| C1 | No prejudice to national security or the Kingdom's vital interests (LAW.29(2)(a)) | **No.** LAW.29(4) allows exemptions from (b) and (c) only. |
| C2 | Adequate protection abroad, at least equivalent to the Law's, per SDAIA's assessment (LAW.29(2)(b), TR.3) | Yes, through a TR.4(2) case |
| C3 | Only the minimum data needed (LAW.29(2)(c)) | Yes, through a TR.4(2) case |

C2: no adequacy list is bundled with this plugin. Never name a country as adequate; write `[VERIFY on SDAIA's site]`. If C2 and C3 are both met with evidence, no TR.4 case is needed; go to Part E only if TR.7(1)(b) applies.

## Part D: Exemption case and its safeguard (TR.4)

Used only when C2 or C3 (or both) is not met. Name the case **before** the safeguard; the safeguard follows from the case. Check every condition of the case.

| Case | When it applies | Safeguard the case requires | Sensitive data? |
|---|---|---|---|
| D-a | Between public bodies, to implement an agreement the Kingdom is party to or to serve its interests | Standard data-protection provisions in the agreement or memorandum | Not excluded by the text |
| D-b | Non-recurring or for a limited period, and a limited number of data subjects | Standard contractual clauses, or the recipient holds an accreditation certificate from a licensed body | **Editions differ** (see note); work on: excluded |
| D-c | Necessary for central operations, and the controller is part of a multinational group | Binding common rules or standard contractual clauses; or the recipient holds an accreditation certificate | Not excluded by the text |
| D-d | To provide a service or benefit directly to the data subject without violating their expectations or interests | The recipient holds an accreditation certificate | **Excluded** |
| D-e | Necessary for scientific research and studies, limited to the minimum data | Standard contractual clauses or a recipient with an accreditation certificate | **Excluded** under both routes |

Note on D-b: the English edition ties "the data is not sensitive" to the certificate alternative only ("Alternatively, if … an approval certificate … and the data is not sensitive"), so sensitive data could pass with standard contractual clauses. The Arabic edition places «وألا تكون تلك البيانات بيانات حساسة» after both alternatives, which excludes sensitive data from the whole case. Give both readings and work on the Arabic one (excluded). D-e: both editions place the condition after both routes and say the data must not be sensitive; sensitive data cannot use D-e.

Safeguards must ensure compliance with the Law and protect data subjects' rights, including the right to complain and seek compensation (TR.4(3)). SDAIA may review the safeguards (TR.4(4)). Standard contractual clauses: choose the template (controller to controller, controller to processor, processor to processor, processor to controller) and fill the appendices only; the clause text cannot be changed.

If no case fits, stop: the transfer should not go ahead on the current facts; escalate to legal counsel or SDAIA.

## Part E: Transfer risk assessment (TR.7)

Required before the transfer when (TR.7(1)):
- (a) it relies on a TR.4 case (any of D-a to D-e); or
- (b) sensitive data is transferred or disclosed continuously or on a widespread basis.

Cover the six elements TR.7(2)(a)–(f) (codes X1–X6 in `related-assessments.md`). The English risk-assessment guideline lacks most of its Phase Two pages; use the Arabic guideline for Phase Two and say so.

## Part F: Keep it lawful

| # | Duty | Source |
|---|---|---|
| F1 | Record the transfer in the record of processing: description, legal basis, recipients | IR.33(5)(g) |
| F2 | Record each disclosure with its date, method and purpose | IR.20(6) |
| F3 | Sector rules may add conditions (for example the central bank's powers are preserved; check the sector regulator's outsourcing and cloud rules) | LAW.30(1) |
| F4 | If the safeguards fail or SDAIA finds them inadequate, the exemption lapses: halt the transfer and notify the recipients | TR.6(1)–(2) |
| F5 | Onward transfers remain under the Law | TR.5 |

## Verdict line

One of: **Route found** (purpose, conditions or case, safeguard, risk assessment status); **Route found, evidence missing** (list it); **No route on the current facts** (stop and escalate). Never "compliant" or "approved".

# Screening questions for a website or app (suggested method)

Sources: Personal Data Protection Law (LAW), Arts. 1, 4, 5, 7, 8, 10–15, 17–19, 21, 25, 26, 29, 34; Implementing Regulation of the PDPL (IR), PDF of July 2025, Arts. 3–13, 15, 17–20, 22, 23, 25, 28, 29, 32, 37; Regulation on Personal Data Transfer outside the Kingdom (TFR) v2.0.

Written for this plugin in its own words, mapped to the Saudi texts. Branching question sets for websites are common privacy practice; no third-party wording is reproduced. **Label as "suggested method, not prescribed by the Law or SDAIA".**

Use it to collect the facts for an impact assessment, or as a health check of an existing website, portal or mobile app. Ask in batches by section. Skip a section when its gate question is No. Each answer feeds a template element (E1–E8) or a trigger (T1–T7).

## S1 Background (gate: none)

1. Name, address or store listing, and what the site or app does. → E2
2. New or existing? If existing, has it been checked before, and when? → E2
3. Links to other sites, subdomains, embedded forms or third-party scripts (analytics, chat, maps, payments)? List them. → E2, S4
4. Who owns it inside the organisation? → sign-off
5. Is a privacy policy published and easy to find before any data is given? → LAW.12, IR.4

## S2 Personal data and identity (gate: does it handle personal data at all, including IP addresses, device IDs or cookies linked to a person?)

1. What personal data, by category? Any sensitive data (LAW.1(11)), credit data or national ID / iqama numbers? → E3, trigger T1 (`dpia-triggers.md`)
2. Can people use it without identifying themselves (browse, ask a question, give feedback)? If not, is identity really needed for that function? → LAW.11, IR.19
3. Does it create identifiers for users, or reuse identifiers issued by another body (national ID, a government single sign-on)? Why, and are they disclosed? → E2, LAW.15
4. Are minors or people lacking capacity among the users? How is that known, and who consents for them? → trigger T3, IR.13
5. Is data anonymised or aggregated for statistics? How is re-identification prevented? → IR.9

## S3 Collection and notice (gate: does it collect data the organisation did not already hold?)

1. Collected directly from the person, or from someone else (a referrer, a partner, a public source)? If not directly, which LAW.10 case applies? → LAW.10, IR.15
2. Is there a notice where the data is taken (form, screen), not only in the policy? → LAW.13, IR.4
3. What is the legal basis per purpose? If consent: is it separate per purpose, recorded, and as easy to withdraw as to give? Is it a condition for a service it is not needed for? → LAW.5, LAW.7, IR.11, IR.12
4. Cookies and tracking: which are not strictly needed, and on what basis are they set? → LAW.5, LAW.11

## S4 Use, sharing and processors (gate: none)

1. Is existing data (customer records, accounts) used by the site or app? Were people told of this use when it was first collected? → LAW.10, IR.18
2. Any use for a second purpose (marketing, analytics, model training)? Basis and notice for it? → LAW.10, LAW.25, LAW.26, IR.18, IR.28, IR.29
3. Which third parties receive or can access the data (hosting, analytics, chat, payments, support)? For each: processor or independent recipient? → LAW.8, LAW.15
4. For each processor: written contract with the IR.17 points; can the organisation still direct how the data is held, secured and destroyed? → IR.17(1)–(5)
5. For each independent recipient: which LAW.15 case allows the disclosure? → LAW.15, IR.20

## S5 Outside the Kingdom (gate: is data stored, backed up, processed or reachable from outside the Kingdom?)

1. Where are hosting, backups and any content delivery or support located? Record countries, not providers. → E3
2. Can anyone outside the Kingdom reach the data, including remote support or administration? Remote access may count as transfer or disclosure; record it and flag it for qualified review. → LAW.29
3. Purpose, conditions and route under LAW.29 and the TFR; is a TFR.7 risk assessment needed? → LAW.29, TFR.2–TFR.7

## S6 Quality, security and retention (gate: none)

1. How is the data kept accurate and up to date? Can users correct it themselves? → LAW.14
2. Where is the data stored, who can access it, and is access role-based and reviewed? → LAW.19, IR.23
3. Which security measures apply (see `measure-catalogue.md`)? Is the site or app tested for vulnerabilities? → IR.23
4. Retention period per category, and how data is destroyed or anonymised at the end. → LAW.18, IR.8, IR.9

## S7 Rights (gate: none)

1. How can people see, get a copy of, correct and ask to destroy their data? Within 30 days? → LAW.4, LAW.21, IR.3, IR.5–IR.8
2. While a person contests the accuracy of their data, can processing be restricted until it is checked? → IR.7(1)
3. When data is corrected, are the parties it was disclosed to told? → LAW.17, IR.7(3), IR.22
4. Is there a way to complain to the organisation (a DPO task where one is appointed, IR.32(3)(e))? Telling people they may complain to SDAIA (LAW.34, IR.37) is good practice, not a stated duty.

## After screening

- Any Yes on triggers T1–T7 (`dpia-triggers.md`) → a full impact assessment is required.
- Otherwise record the screening as the evidence for "not required on the facts given" and offer a voluntary assessment.
- Gaps found (no notice, no processor contract, unknown hosting country) go to "Open points" whatever the outcome.

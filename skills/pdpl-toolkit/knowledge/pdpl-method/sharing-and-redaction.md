# Checking a document before it is shared (suggested method)

Sources: Personal Data Protection Law (LAW), Arts. 1(8), 8, 11, 15; Implementing Regulation of the PDPL (IR), PDF of July 2025, Arts. 17, 19, 20(2)(c), 20(3), 20(4), 20(6); SDAIA Personal Data Destruction, Anonymization and Pseudonymisation Guideline (G-DAE), version 1.0, August 2024, "Third: Pseudonymisation" (pp. 8–9).

Written for this plugin (December 2026). The practices below come from document-security practice and from testing an open-source PDF redaction verifier on English and Arabic files; no third-party text or code is reproduced. **Label as "suggested method, not prescribed by the Law or SDAIA".**

Use it before a document that holds personal data leaves the organisation: a reply to SDAIA or another regulator, a breach notice or its attachments, evidence for an audit, a file for a processor, a court or a third party.

## Quick check

1. Does the recipient need the personal data at all, and which types?
2. Removed with a tool that deletes the text (not boxes or shapes)?
3. Metadata, comments, hidden content and attachments cleared?
4. Final file searched for the listed values, Arabic normalised, every page looked at?
5. Disclosure recorded (IR.20(6))?

## 1. Send less (the legal part)

- Include only the personal data the recipient needs for the purpose (LAW.11, IR.19).
- Requests from a public entity, regulator or court for security, another law, judicial requirements, public health or safety, or to protect someone's life or health (LAW.15(3)–(4)): document the request and identify exactly which data types it requires (IR.20(3)(a)–(b)); send only those.
- Other disclosures to third parties: limit to the minimum data needed (IR.20(2)(c)). Data that identifies a person other than the data subject: balance both persons' rights and pseudonymise that person's data whenever possible (IR.20(4)(a)–(b); not for LAW.15(3)–(4) cases). G-DAE (p. 9) asks for pseudonymisation whenever personal data is disclosed.
- A file sent to a processor is not a disclosure (LAW.1(8)); it is governed by the processing contract (LAW.8, IR.17).
- If a summary, a count or a pseudonymised extract would do, send that instead of the source document.

## 2. Remove, do not cover

A black box, a highlight in black, white text, a shape placed over text, or cropping in a viewer hides text on screen only; the text stays in the file and can be copied or extracted. Use a tool that deletes the text under the area and then saves a new file.

## 3. Places where data hides in a file

| Place | What to check |
|---|---|
| Text under boxes | Copy-paste or text extraction of the redacted area returns nothing |
| Document properties and metadata | Author, title, subject, keywords, custom fields, embedded XML metadata |
| Comments, notes, tracked changes | Removed, not only hidden |
| Form fields | Values cleared or flattened |
| Bookmarks and outline titles | Often carry names or case numbers |
| Attachments and embedded files | Removed or checked one by one |
| Layers | Hidden layers removed |
| Earlier versions inside the file | A PDF saved by appending keeps earlier text; save as a new file |
| Alternative text and tags | Accessibility text for images and tables |
| Page thumbnails | Can show the page before redaction |
| Spreadsheets | Hidden rows, columns and sheets, filters, named ranges, pivot caches, cell comments |
| Word files | Tracked changes, comments, hidden text, headers and footers, document properties |
| Images and scans | Text inside a picture is not found by text checks; look at every page |
| Hidden OCR text layer | Scanned pages often carry invisible text; remove it under redacted areas, or turn the page into an image only |
| File name and email | The file name and the covering email often repeat the name or ID |

## 4. Verify the final file, not the source

1. Open the file that will actually be sent.
2. Make a list of the values that must not appear (names, national ID or iqama numbers, IBANs, phone numbers, case numbers). Keep the list itself confidential.
3. Search the file for each value in all the forms it may take (see 5).
4. Run a redaction verifier on the final PDF, on the organisation's own device, not an online service. Supply the list of values. A verifier that requires "no text at all" will always fail a partly redacted document; for those, what matters is that none of the listed values is found.
5. Look at every page as an image for text inside pictures or scans.
6. Record what was sent, to whom, when, the LAW.15 case for the disclosure (for a processor, the processing contract instead), and who checked it. Recording disclosures is required: dates, methods and purposes go in the record of processing (IR.20(6)); for public-entity requests the request itself is documented (IR.20(3)(a)).

## 5. Arabic documents

Tested result: a check that compares the listed values byte for byte with the text inside a PDF missed an Arabic name and an ID in Arabic-Indic digits that were only covered by a black box, because PDFs often store Arabic in joined presentation forms. After extracting the text and normalising it, both were found. So for Arabic:

- Extract the text, then normalise it (Unicode NFKC, which turns presentation forms into normal letters) and remove direction marks before searching.
- After NFKC, remove tatweel (ـ) and diacritics (harakat).
- Treat ى and Persian ی as ي, and Persian ک as ك.
- If extraction gives reversed Arabic (visual order), also search the reversed string, or use a tool that extracts in logical order.
- Search each number in both digit sets: Arabic-Indic (١٢٣) and Western (123), and also Persian digits (۱۲۳).
- Search names with and without hamza and taa marbuta variants (أحمد / احمد, ـة / ـه) and with and without "ال".
- Where text extraction returns little or nothing, treat the page as an image and check it visually.

## 6. Name tools by kind

In outputs, name tools by kind ("a redaction tool that deletes the text", "a PDF redaction verifier", "a text extraction tool"), never by product or company name, including the office or PDF software the user already has.

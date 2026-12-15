# Destruction: what to do and what counts as evidence

Sources: Personal Data Protection Law (LAW), Arts. 4(5), 18; Implementing Regulation of the PDPL (IR), PDF of July 2025, Arts. 3, 8, 9, 12; SDAIA Personal Data Destruction, Anonymization and Pseudonymisation Guideline (G-DAE), version 1.0, August 2024, "First: Personal Data Destruction" (pp. 6–7) and "Fourth: General Guidelines" items 3–6 (p. 10).

Paraphrased; not SDAIA's text. The evidence checklist is a suggested method written for this plugin.

## When destruction is due (IR.8(1))

On the data subject's request; when the data is no longer needed for its purpose; when consent is withdrawn and was the only basis; when the controller learns the processing is unlawful. LAW.18 and other laws may require keeping some data (IR.8(3)); then keep only what that law needs and destroy the rest.

## What destruction must cover (IR.8(2), G-DAE)

1. Notify the parties the data was disclosed to and ask them to destroy it (IR.8(2)(a)–(b)).
2. Destroy all copies in the controller's systems, including backups, subject to regulatory requirements (IR.8(2)(c)).
3. Destruction is permanent and irreversible: the data cannot be accessed, recovered or identified. Archiving or backing up is not destruction (G-DAE).
4. Paper is shredded securely (G-DAE item 4).
5. Keep detailed records of destruction and anonymisation: the technique used and why it was chosen, available to the competent authority (SDAIA) on request (G-DAE item 5).

## Evidence of destruction (suggested method)

A hash of the person's identifier, or a "receipt" generated from a list the user typed, proves nothing about the deletion. Evidence is a record of what was actually done:

| Item | Example of evidence |
|---|---|
| Request or trigger | Request reference and date, or the retention rule that expired |
| Scope | Systems and stores searched (production, data warehouse, logs, file shares, email, paper), found yes / no |
| Method per store | Deletion, overwriting, secure erasure, anonymisation (with IR.9 assessment), shredding; why that method |
| Backups | Destroyed now. If the controller instead waits for the backup cycle to remove them, record the date and the control that stops restoring the data meanwhile; waiting is an interpretation, not stated in IR.8(2)(c), so mark it as *Assessment* and record why immediate destruction is not feasible |
| Recipients and processors | Who was asked to destroy, when, and their written confirmation |
| Data kept | What was kept, under which law or article (LAW.18(2), IR.8(3)) and until when |
| Who and when | Person who carried it out, person who checked it, dates |
| Reply to the data subject | Sent within the IR.3 period, with what was destroyed and what was kept and why |

Keep the evidence record itself free of the destroyed data: refer to the person by request reference, not by their identifiers.

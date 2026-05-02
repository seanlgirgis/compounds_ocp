# CITATION_RULES.md — Compounds_OCP

## Purpose

This file defines how citations must work in the Compounds_OCP repository.

The project creates pharmacist-reviewable draft documents for Ontario non-sterile compounding compliance. Because the documents involve safety, handling, exposure controls, storage, cleaning, and compliance decisions, source traceability is mandatory.

## Core Citation Rule

Every safety or compliance statement must be traceable to a source.

This includes statements about:

- SDS hazards
- Exposure routes
- PPE
- Ventilation
- Respiratory protection
- Reproductive toxicity
- First aid
- Spill response
- Handling
- Storage
- Disposal
- Cleaning
- NIOSH status
- WHMIS / health hazard status
- OCP expectations
- NAPRA expectations
- Beyond-use date rationale
- Risk level rationale

## Do Not Invent Citations

Do not cite a source unless the source actually supports the statement.

Do not use fake page numbers.

Do not use fake SDS sections.

Do not cite OCP or NAPRA for a claim unless the claim is actually supported by the OCP or NAPRA document.

If the source is missing, write:

```text
SOURCE REQUIRED
````

If the professional decision needs pharmacist judgment, write:

```text
NEEDS PHARMACIST REVIEW
```

## Preferred Citation Format

Use this format for SDS evidence:

```text
[Source: SDS - Ingredient Name, Section X]
```

Example:

```text
[Source: SDS - Miconazole Nitrate, Section 8]
```

Use this format for OCP evidence:

```text
[Source: OCP - Document Name, section/title]
```

Use this format for NAPRA evidence:

```text
[Source: NAPRA - Document Name, section/title]
```

Use this format for pharmacy-provided intake:

```text
[Source: Pharmacy Intake - Compound Name]
```

Use this format for product monographs:

```text
[Source: Product Monograph - Product Name, section/title]
```

## Page Numbers

When page numbers are available, include them:

```text
[Source: SDS - Ingredient Name, Section 8, p. 4]
```

If page numbers are not available, use the section number or section title.

## Evidence Table Requirement

Before generating final-looking documents, each compound should have an evidence table.

The evidence table should capture:

* compound_id
* ingredient_name
* source_type
* source_filename
* source_section
* source_page
* evidence_text
* extracted_claim
* confidence
* needs_review

## Confidence Values

Use simple confidence values:

```text
high
medium
low
```

Use `high` only when the source text clearly supports the extracted claim.

Use `medium` when the source supports the claim but wording needs review.

Use `low` when extraction is uncertain, partial, or the source text is unclear.

Low-confidence claims must be marked for pharmacist review.

## Citation Quality Checks

Generated documents should fail validation if:

* A citation-required section has no citation.
* A generated claim uses a fake or unknown source.
* A source filename does not exist.
* A risk-level rationale has no supporting evidence.
* SDS evidence is missing for an ingredient.
* The document says `Final`, `Approved`, `Certified`, or `Compliant` without pharmacist approval.

## Safe Language

Use:

```text
Draft for pharmacist review
```

Use:

```text
Based on available source evidence...
```

Use:

```text
The following evidence should be reviewed by the pharmacist...
```

Avoid:

```text
This compound is compliant.
```

Avoid:

```text
This document is approved.
```

Avoid:

```text
No risk exists.
```

Avoid:

```text
Safe for all personnel.
```

## Pharmacist Review

Citations support traceability, but they do not replace pharmacist review.

Every generated run book must include a pharmacist review/signoff section.

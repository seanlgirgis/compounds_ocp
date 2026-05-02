# COMPLIANCE_RULES.md — Compounds_OCP

## Purpose

This file defines the compliance rules for the Compounds_OCP repository.

The project creates pharmacist-reviewable draft documents for Ontario non-sterile compounding compliance.

The documents are intended to support, not replace, the professional judgment of the pharmacist or designated compounding supervisor.

## Core Rule

No generated document may be treated as final until reviewed and approved by the pharmacist or designated compounding supervisor.

Every generated document must include a review/signoff area.

## Source-Based Work Only

Do not invent compliance facts.

Do not invent:
- SDS hazards
- PPE requirements
- NIOSH classifications
- WHMIS classifications
- OCP requirements
- NAPRA requirements
- beyond-use dates
- storage requirements
- cleaning requirements
- risk level rationale

If evidence is missing, write:

```text
SOURCE REQUIRED
````

or:

```text
NEEDS PHARMACIST REVIEW
```

## Source Priority

Use sources in this order:

1. Pharmacy-provided compound intake / recipe
2. Pharmacy-provided SDS documents
3. Pharmacy-provided product monographs or manufacturer documents
4. OCP documents
5. NAPRA documents
6. NIOSH hazardous drug list, when applicable
7. WHMIS / Hazardous Products Act hazard information, when applicable
8. Other reputable sources only when needed

## Required Document Sections

Each compound run book should eventually include:

* Cover page
* Compound summary
* Formula / recipe
* Ingredients and quantities
* Master formulation record
* SDS evidence table
* Unified compound SDS-style safety summary
* Non-sterile compounding risk assessment
* PPE and exposure controls
* Packaging requirements
* Storage precautions
* Beyond-use date information
* Cleaning procedure
* References / citations
* Pharmacist review and approval signoff

## Risk Assessment Rules

Risk assessment drafts must clearly show:

* Ingredient list
* SDS availability
* NIOSH status
* WHMIS / health hazard status
* Ventilation requirement
* Reproductive toxicity status
* Frequency of compounding
* Quantity prepared
* Concentration concern
* Simple / moderate / complex determination
* Exposure routes
* PPE
* Microbial contamination risk
* Cross-contamination risk
* Assigned draft risk level
* Rationale
* Pharmacist review/signoff

If the evidence is incomplete, the risk level must be marked as draft.

## SDS Evidence Rules

For each SDS, extract and preserve evidence from:

* Section 2: Hazard identification
* Section 4: First aid measures
* Section 5: Fire-fighting measures
* Section 6: Accidental release measures
* Section 7: Handling and storage
* Section 8: Exposure controls / personal protection
* Section 10: Stability and reactivity
* Section 11: Toxicological information
* Section 13: Disposal considerations

If a section is missing or unreadable, mark it as:

```text
SOURCE REQUIRED
```

## Citation Rule

Every safety, hazard, PPE, storage, cleaning, exposure, or compliance statement must have a source citation.

Preferred citation format:

```text
[Source: SDS - Ingredient Name, Section X]
```

or:

```text
[Source: OCP Document Name, section/title]
```

or:

```text
[Source: NAPRA Document Name, section/title]
```

## Output Rule

Generated documents must use careful language.

Use:

```text
Draft for pharmacist review
```

Do not use:

```text
Approved
Final
Compliant
Certified
```

unless the pharmacist has explicitly approved the document.

## Automation Rule

Do not build a RAG system, web app, database, or complex automation until the basic document workflow works for one compound.

The first goal is one clean, pharmacist-reviewable draft compound run book.

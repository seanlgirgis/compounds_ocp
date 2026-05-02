# PROJECT_PLAN.md — Compounds_OCP

## Purpose

This plan defines the next small milestones for the Compounds_OCP repository.

The project creates pharmacist-reviewable Ontario non-sterile compounding run books.

The current working prototype is for:

**Magic Mouthwash KGH**

## Working Style

Baby steps only.

One small change at a time.

Do not overbuild.

Do not start RAG, database, web app, or broad automation until the first compound workflow is stable.

## Milestone 1 — Preserve Current Prototype

Status: In progress

Goal:

Create a stable, reviewable prototype package for Magic Mouthwash KGH.

Completed:
- Repository control files created.
- Folder skeleton created.
- Template compound files created.
- Magic Mouthwash intake created.
- Magic Mouthwash ingredients created.
- Risk assessment draft Markdown created.
- Word generator script created.
- Pharmacy logo added.
- Branded Word draft generated.
- Prototype output folder created.
- README_FOR_ADEL.md created.
- PROJECT_STATE.md created.

Remaining:
- Add PROJECT_PLAN.md.
- Add NEXT_CHAT_PROMPT.md.
- Add PROJECT_STATE.md and PROJECT_PLAN.md to ChatGPT Project Sources.

## Milestone 2 — Confirm Document Direction With Adel

Status: Not started

Goal:

Confirm the intended compliance document package.

Questions for Adel:
- Should the main run book include a “Unified Compound SDS Summary”?
- Should original ingredient SDS files be kept as supporting documents?
- Should the project avoid calling the combined summary a “single SDS”?
- What final document types are needed: Word, PDF, or both?
- Does Adel want one complete run book per compound or separate documents per compound?

Preferred current direction:
- Main Word run book.
- Unified Compound SDS Summary section inside the run book.
- Original SDS files stored as supporting evidence.
- PDF only after pharmacist review.

## Milestone 3 — Add Unified Compound SDS Summary Draft

Status: Not started

Goal:

Create this file:

```text
compounds\magic_mouthwash_kgh\draft\unified_compound_sds_summary_draft.md
````

This draft should include:

* Ingredient SDS reviewed
* Combined hazards
* Routes of exposure
* First aid summary
* PPE and exposure controls
* Handling precautions
* Storage precautions
* Spill response
* Cleaning/disposal notes
* Citation placeholders
* Pharmacist review notes

Use safe title:

```text
Unified Compound SDS Summary
```

Avoid title:

```text
Single SDS
```

unless pharmacist explicitly confirms it.

## Milestone 4 — Collect Source Documents

Status: Not started

Goal:

Collect and store required source documents.

Needed:

* SDS for Diphenhydramine HCl
* SDS for Dexamethasone
* SDS for Tetracycline
* SDS for Nystatin oral solution
* decision whether distilled water needs SDS support
* product monographs where available
* OCP source documents
* NAPRA source documents
* pharmacy SOPs if available

Suggested storage:

```text
source_library\sds\
source_library\ocp\
source_library\napra\
source_library\product_monographs\
source_library\pharmacy_sops\
```

## Milestone 5 — Source Folder Structure and Source Index

Status: In progress

Goal:

Create and maintain a stable source folder structure plus a traceability index for downloaded/supporting documents.

Required folders:

* source_library\sds
* source_library\ocp
* source_library\napra
* source_library\product_monographs
* source_library\ingredient_documents
* source_library\recipes
* source_library\pharmacy_sops
* outputs\main_documents

Required index file:

```text
source_library\source_index.md
```

Each source entry should capture:

* source_id
* source_type
* topic_or_ingredient
* local_file_path
* original_url
* date_downloaded
* notes
* pharmacist_reviewed

## Milestone 6 — Build Evidence Table

Status: Not started

Goal:

Create source-backed evidence records for Magic Mouthwash.

Target file:

```text
compounds\magic_mouthwash_kgh\evidence_table.json
```

Each evidence item should include:

* evidence_id
* ingredient_name
* source_type
* source_filename
* source_section
* source_page
* evidence_text
* extracted_claim
* claim_category
* confidence
* needs_pharmacist_review

## Milestone 7 — Update Run Book With Evidence

Status: Not started

Goal:

Update the Magic Mouthwash run book so safety and compliance claims cite real sources.

Update:

* risk assessment draft
* unified SDS summary
* Word generator
* Word output

Do not remove pharmacist review language.

Do not mark final or approved.

## Milestone 8 — Create Reusable Compound Workflow

Status: Not started

Goal:

After Magic Mouthwash works, generalize scripts/templates for any compound.

Possible future scripts:

* prepare_compound_folder.py
* validate_compound_intake.py
* generate_risk_assessment_draft.py
* generate_unified_sds_summary.py
* generate_runbook_docx.py

## Milestone 9 — Consider RAG Later

Status: Not started

RAG is not the first step.

Only consider RAG after:

* source folder structure is stable
* evidence table format is stable
* at least one compound run book is reviewed by Adel
* citation requirements are proven
* document generation is repeatable

Potential future RAG use:

* search OCP/NAPRA source library
* search SDS library
* retrieve relevant evidence
* support citation-backed drafting

RAG must not replace pharmacist review.

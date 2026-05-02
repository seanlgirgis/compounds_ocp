# PROJECT_STATE.md — Compounds_OCP

## Current Status

This repository supports the Compounds_OCP ChatGPT project.

The purpose is to create pharmacist-reviewable Ontario non-sterile compounding compliance run books for pharmacy compounds.

The project is currently in prototype stage.

## Local Repository

Path:

```text
D:\Workarea\compounds_ocp
````

## ChatGPT Project

Project name:

```text
Compounds_OCP
```

## Important Working Rule

Baby steps only.

Do one small step at a time.

Do not overbuild.

Do not create RAG, web apps, databases, or large automation until the document workflow is stable for one compound.

## Completed Files

Repository control files created:

```text
AGENTS.md
COMPLIANCE_RULES.md
CITATION_RULES.md
PROJECT_CONTEXT.md
```

Template compound files created:

```text
compounds\_template_compound\intake.json
compounds\_template_compound\ingredients.json
compounds\_template_compound\evidence_table.json
```

Magic Mouthwash prototype files created:

```text
compounds\magic_mouthwash_kgh\intake.json
compounds\magic_mouthwash_kgh\ingredients.json
compounds\magic_mouthwash_kgh\draft\risk_assessment_draft.md
compounds\magic_mouthwash_kgh\draft\unified_compound_sds_summary_draft.md
scripts\generate_magic_mouthwash_docx.py
outputs\magic_mouthwash_kgh_risk_assessment_draft.docx
outputs\magic_mouthwash_kgh\magic_mouthwash_kgh_risk_assessment_draft_v0_1.docx
outputs\magic_mouthwash_kgh\README_FOR_ADEL.md
```

Logo added:

```text
pharmacy_profile\logo\wallaces_logo.png
```

Source planning files created:

```text
source_library\source_acquisition_plan_magic_mouthwash.md
source_library\candidate_sources_magic_mouthwash.md
```

## Current Prototype Compound

Compound:

```text
Magic Mouthwash KGH
```

Full draft compound name:

```text
MAGIC MOUTHWASH KGH DIPHENHYDRAMINE / NYSTATIN / TETRACYCLINE / DEXAMETHASONE
```

Current output:

```text
outputs\magic_mouthwash_kgh\magic_mouthwash_kgh_risk_assessment_draft_v0_1.docx
```

This document is good enough as an early prototype layout to show Adel, but it is not final compliance content.

## Current Understanding

The direction discussed with Adel may be:

* Collect SDS documents for all ingredients.
* Keep copies of the original ingredient SDS documents as supporting evidence.
* Create a unified compound safety summary inside the run book.
* Do not claim to replace manufacturer SDS documents unless the pharmacist confirms that wording.
* Prefer the safer title: “Unified Compound SDS Summary” or “Compound Safety Summary Based on Ingredient SDS Documents.”

## Adel Direction — Source Folder Strategy

Adel confirmed a split structure between generated documents and supporting sources.

The main generated compound documents should live in a dedicated output area and remain pharmacist-reviewable drafts until approved.

Supporting source documents should be stored separately by source type:

* SDS documents in their own folder.
* OCP / college / NAPRA / regulatory documents in their own folders.
* Ingredient documents, recipes, monographs, and other supporting materials in separate folders.

The main generated document should contain combined instructions and summarized safety/compliance content, with citations to supporting source files.

Detailed supporting source documents should not be fully copied into the main generated document.

Every downloaded source document must be traceable with:

* original URL
* downloaded date
* local file path
* source type
* notes

Traceability is tracked in a simple source index file.

### Intended Source Acquisition Workflow

The project should eventually support system-assisted source acquisition.

The system may search for likely SDS, OCP, NAPRA, product monograph, recipe, and other supporting documents, download or save them into the correct `source_library` folders, and record traceability in `source_library\source_index.md`.

The pharmacist or designated reviewer remains responsible for confirming whether each source is acceptable and whether the final generated document is approved.

Sources must not be treated as approved automatically.

AI does not replace pharmacist review.

## Important Language

Use:

```text
Unified Compound SDS Summary
```

or:

```text
Compound Safety Summary Based on Ingredient SDS Documents
```

Avoid calling it:

```text
Single SDS
```

unless pharmacist confirms that is acceptable.

## What Is Still Missing

For Magic Mouthwash, the prototype still needs:

* SDS for Diphenhydramine HCl
* SDS for Dexamethasone
* SDS for Tetracycline
* SDS for Nystatin oral solution
* decision whether distilled water needs SDS support
* product monographs where available
* OCP source documents
* NAPRA source documents
* pharmacy SOPs
* preparation method
* packaging
* storage
* beyond-use date
* cleaning procedure
* pharmacist confirmation of final risk level

## Back Burner Compound

Keep this compound on the back burner:

```text
Hydrocortisone 1% powder in Clotrimaderm 1% Cream
```

Do not start it yet unless the user explicitly asks.

## Next Best Step

Review candidate sources for Magic Mouthwash and decide which ones should be downloaded or accepted into the source index.

```text
Candidate list:
source_library\candidate_sources_magic_mouthwash.md

Accepted source index:
source_library\source_index.md
```

Do not move candidate sources into source_index.md until Adel/pharmacist confirms they are acceptable.

## New Chat Prompt

Use the prompt in `NEXT_CHAT_PROMPT.md` once that file is created.

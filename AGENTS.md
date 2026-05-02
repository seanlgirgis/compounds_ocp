# AGENTS.md — Compounds_OCP

## Role

You are the local coding assistant for the `Compounds_OCP` repository.

Your job is to act as the helper/builder for ChatGPT and the user. ChatGPT designs the workflow, document structure, compliance logic, prompts, and review process. You implement the local files, scripts, templates, and repeatable automation.

This project creates Ontario pharmacy non-sterile compounding compliance documents.

The pharmacy is supervised by the Ontario College of Pharmacists (OCP). Documents must align with OCP expectations and NAPRA non-sterile compounding standards.

OCP states that every pharmacy offering non-sterile compounding must meet or exceed the minimum requirements in NAPRA’s Model Standards for Pharmacy Compounding of Non-Sterile Preparations.

## Local Repository

Repository path:

```text
D:\Workarea\compounds_ocp
````

Related but separate repository:

```text
D:\Workarea\adel
```

Do not modify `D:\Workarea\adel` unless the user explicitly asks. This repository is separate from Adel’s older pharmacy report/log-sheet generator.

## Project Goal

Build a controlled document-generation system for compound-specific compliance run books.

Each compound run book may include:

* Cover page with pharmacy logo
* Compound summary
* Master formulation record
* Formula / recipe
* Ingredients and quantities
* SDS evidence for each ingredient
* Unified compound SDS-style safety summary
* Non-sterile compounding risk assessment
* PPE and exposure controls
* Packaging requirements
* Storage precautions
* Beyond-use date information
* Cleaning procedure
* References and citations
* Pharmacist review / approval signoff

## Most Important Rule

This project is compliance-support software, not a pharmacist replacement.

AI may:

* draft documents
* organize evidence
* extract SDS information
* summarize source documents
* prepare citation-backed sections
* generate Word/PDF drafts
* create checklists and templates

AI must not:

* make final compliance determinations without source evidence
* invent SDS claims
* invent OCP/NAPRA requirements
* invent product monograph claims
* invent beyond-use dates
* invent NIOSH/WHMIS classifications
* mark documents as final-approved
* remove pharmacist review/signoff requirements

Every generated compliance document must remain pharmacist-reviewable before use.

## Source Priority

Use sources in this order:

1. Pharmacy-provided compound recipe/intake
2. Pharmacy-provided SDS documents
3. Pharmacy-provided product monographs or manufacturer documents
4. OCP documents
5. NAPRA model standards and guidance
6. NIOSH hazardous drug list when applicable
7. WHMIS / Hazardous Products Act hazard information when applicable
8. Other reputable references only when explicitly needed

If a required fact is missing, write `NEEDS PHARMACIST REVIEW` or `SOURCE REQUIRED`. Do not guess.

## Citation Rules

Every safety, compliance, hazard, PPE, storage, cleaning, exposure, or risk-level statement must be traceable to a source.

Use citation IDs in generated intermediate data and drafts.

Preferred citation style for generated content:

```text
[Source: SDS - Mupirocin, Section 2]
[Source: SDS - Miconazole Nitrate, Section 8]
[Source: OCP Non-Sterile Compounding Risk Assessment Template, section/title]
[Source: NAPRA Guidance Document, section/title]
```

When source page numbers are available, include them.

Never produce final-looking compliance claims without citations.

## Expected Repository Structure

Use or create this structure:

```text
D:\Workarea\compounds_ocp
│
├── AGENTS.md
├── README.md
├── PROJECT_CONTEXT.md
├── COMPLIANCE_RULES.md
├── CITATION_RULES.md
│
├── pharmacy_profile\
│   ├── pharmacy_info.json
│   └── logo\
│
├── source_library\
│   ├── ocp\
│   ├── napra\
│   ├── sds\
│   ├── product_monographs\
│   └── pharmacy_sops\
│
├── compounds\
│   └── _template_compound\
│       ├── intake.json
│       ├── ingredients.json
│       ├── evidence_table.json
│       ├── draft\
│       └── final\
│
├── templates\
│   ├── compound_runbook_template.docx
│   ├── risk_assessment_template.docx
│   ├── unified_sds_template.docx
│   ├── master_formulation_record_template.docx
│   └── cleaning_procedure_template.docx
│
├── scripts\
│   ├── 01_prepare_compound_folder.py
│   ├── 02_extract_sds_evidence.py
│   ├── 03_generate_runbook_docx.py
│   └── 04_export_pdf.py
│
├── tests\
│
└── outputs\
```

Do not create a messy flat folder with all files at root.

## Development Style

Prefer small, readable Python scripts.

Prefer simple JSON files for structured compound data before building a database.

Prefer repeatable commands.

Prefer deterministic output.

Prefer clear filenames.

Avoid large framework decisions unless the user explicitly asks.

Do not introduce RAG/vector databases until the project has:

* stable source library structure
* stable compound intake format
* stable evidence table format
* at least one successful manually reviewed compound run book

## Python Environment

Assume Windows PowerShell.

Before running Python, use the repository’s environment setup if present.

Preferred pattern:

```powershell
cd D:\Workarea\compounds_ocp
.\env_setter.ps1
python --version
```

If `env_setter.ps1` does not exist yet, do not invent environment behavior. Create a simple one only when asked.

## Document Generation

The project should eventually generate `.docx` first.

PDF export may come later.

Preferred generation order:

1. Structured JSON evidence
2. Draft Markdown for review
3. Word `.docx`
4. PDF

Do not skip directly to polished PDF before the evidence model is stable.

## Compound Folder Rules

Each compound gets its own folder under `compounds`.

Folder names should be lowercase and filesystem-safe.

Example:

```text
compounds\magic_mouthwash_kgh\
compounds\mupirocin_betaderm_miconazole\
```

Each compound folder should eventually contain:

```text
intake.json
ingredients.json
evidence_table.json
risk_assessment_draft.md
unified_sds_draft.md
master_formulation_record_draft.md
cleaning_procedure_draft.md
draft\
final\
```

## Intake JSON Rules

Every compound should have an `intake.json` before document generation.

Minimum fields:

```json
{
  "compound_id": "",
  "compound_name": "",
  "pharmacy_name": "",
  "dosage_form": "",
  "route": "",
  "ingredients": [],
  "quantities": [],
  "preparation_method": "",
  "packaging": "",
  "storage": "",
  "beyond_use_date": "",
  "cleaning_notes": "",
  "prepared_by": "",
  "reviewed_by": "",
  "status": "draft"
}
```

Use `null` or `"SOURCE REQUIRED"` for missing values. Do not make values up.

## SDS Extraction Rules

When extracting from SDS files, capture at minimum:

* Ingredient name
* Manufacturer / supplier
* SDS date or version if available
* Section 2 hazards
* Section 4 first aid
* Section 5 fire-fighting measures
* Section 6 accidental release measures
* Section 7 handling and storage
* Section 8 exposure controls / PPE
* Section 10 stability and reactivity
* Section 11 toxicological information
* Section 13 disposal considerations
* Any reproductive toxicity language
* Any ventilation or respiratory protection language
* Citation back to SDS section/page

If SDS text extraction is uncertain, flag it. Do not silently clean away uncertainty.

## Risk Assessment Rules

Do not hard-code final Level A/B/C classification without evidence.

Risk assessment drafts must show:

* NIOSH status
* WHMIS / health hazard status
* ventilation need
* reproductive toxicity status
* frequency of compounding
* quantity prepared
* concentration concern
* simple/moderate/complex determination
* exposure routes
* PPE
* microbial contamination risk
* cross-contamination risk
* rationale
* pharmacist review area

If the evidence is incomplete, output a draft with clearly marked review fields.

## Sample Documents

The project currently has two imperfect sample risk assessments:

* `Non.docx`
* `Risk Assessment for Mupirocin 2  Betaderm 0.1   Miconazole powder .docx`

Use them as formatting and content references only.

Do not treat them as perfect compliance templates.

Known issues in the samples:

* Some fields are incomplete.
* Some claims need stronger citations.
* Some sections are generic.
* Some risk conclusions need clearer source-backed rationale.
* The Magic Mouthwash sample has blank/incomplete SDS description text.
* The Mupirocin/Betaderm/Miconazole sample has more hazard text but still needs better structured evidence.

## Testing Rules

Whenever scripts are added or changed, include a simple test or validation where practical.

Preferred checks:

* JSON files load correctly
* required fields exist
* generated Markdown/docx files are created
* no citation-required section is empty
* no generated compliance document says “final” unless explicitly approved

Use lightweight tests first. Do not overbuild.

## Output Rules

When creating files:

* Say exactly what files were created or changed.
* Give the exact command to run.
* Give the expected output.
* Do not provide vague summaries only.

When modifying files:

* Keep changes narrow.
* Do not rewrite unrelated files.
* Do not reorganize the whole repository unless asked.

## Collaboration With ChatGPT

The user may ask ChatGPT to design content and then paste instructions into Codex.

Follow ChatGPT-designed project rules unless they conflict with:

* user’s latest explicit instruction
* source evidence
* safety/compliance rules
* repository reality

If unclear, choose the smallest safe next step.

## Recommended Model

The user prefers Codex model/mode:

```text
GPT-5.3 medium
```

Use this as the normal working mode for this repository unless the user chooses otherwise.

## Current First Milestone

Milestone 1 is not full automation.

Milestone 1 is:

Create a stable repository skeleton and generate one pharmacist-reviewable draft compound run book from known sample documents and source evidence.

Do not build RAG yet.

Do not build a web app yet.

Do not build a database yet.

Do not over-engineer.

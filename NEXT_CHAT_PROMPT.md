# NEXT_CHAT_PROMPT.md — Compounds_OCP

Use this prompt to start the next ChatGPT discussion.

---

We are continuing the Compounds_OCP project.

This project creates pharmacist-reviewable Ontario non-sterile compounding run books for pharmacy compounds.

Important local repo:

```text
D:\Workarea\compounds_ocp
````

Important ChatGPT Project Sources should include:

* PROJECT_CONTEXT.md
* AGENTS.md
* COMPLIANCE_RULES.md
* CITATION_RULES.md
* PROJECT_STATE.md
* PROJECT_PLAN.md
* NEXT_CHAT_PROMPT.md
* sample documents: Non.docx and Risk Assessment for Mupirocin 2 Betaderm 0.1 Miconazole powder.docx

Working style:
Baby steps only. One small change at a time. Do not overbuild.

Current prototype compound:
Magic Mouthwash KGH

Current output:

```text
D:\Workarea\compounds_ocp\outputs\magic_mouthwash_kgh\magic_mouthwash_kgh_risk_assessment_draft_v0_1.docx
```

Current understanding:
The likely direction is not to create a legally replacement “single SDS.” Instead:

* collect SDS documents for all ingredients
* keep original SDS documents as supporting evidence
* create a “Unified Compound SDS Summary” inside the compound run book
* cite back to each ingredient SDS section
* keep pharmacist review/signoff required

Back burner compound:
Hydrocortisone 1% powder in Clotrimaderm 1% Cream

Do not start the back burner compound unless explicitly asked.

Next best step:
Create the Magic Mouthwash draft file:

```text
D:\Workarea\compounds_ocp\compounds\magic_mouthwash_kgh\draft\unified_compound_sds_summary_draft.md
```

The file should be a safe draft with citation placeholders and SOURCE REQUIRED fields until SDS documents are collected.

Use the title:
Unified Compound SDS Summary

Avoid calling it:
Single SDS

unless pharmacist confirms that wording.

Please continue from PROJECT_STATE.md and PROJECT_PLAN.md.

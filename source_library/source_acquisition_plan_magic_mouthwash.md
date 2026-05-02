# Source Acquisition Plan — Magic Mouthwash KGH

## Goal
Find candidate source documents for Magic Mouthwash KGH ingredients and regulatory support.

## Important Safety Boundary
Candidate sources are not automatically approved.
Adel/pharmacist must review source acceptability before final compliance use.

## Candidate Source Types
- SDS documents
- Product monographs or trusted product references
- OCP / college references
- NAPRA non-sterile compounding references
- Recipe / formulation references if available
- Packaging, storage, beyond-use-date, and cleaning references if available

## Priority Search Targets
- Diphenhydramine HCl SDS
- Dexamethasone SDS
- Tetracycline SDS
- Nystatin oral solution SDS
- Distilled water SDS decision
- OCP non-sterile compounding guidance
- NAPRA non-sterile compounding standards / guidance

## Candidate Source Record Fields
Each candidate source should capture:
- candidate_id
- source_type
- topic_or_ingredient
- title
- organization_or_publisher
- url
- file_type
- reason_it_might_be_relevant
- requires_pharmacist_review
- notes

## Proposed Next Script
Future script name only:

scripts\find_magic_mouthwash_candidate_sources.py

The script should eventually produce:

source_library\candidate_sources_magic_mouthwash.md

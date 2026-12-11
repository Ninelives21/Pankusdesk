# PPS Teacher-led Answered Questions

`questions.json` is the canonical set of paper occurrences for the consolidated unit-wise page. The initial 63 records are an unchanged import of `PPS_Batch1_Master.json`. Preserve occurrence IDs, original wording (including code fences and indentation), marks, source metadata and R25 mappings. Append each new occurrence once, using a stable unique ID. A repeated prompt on a different paper is a separate occurrence because its source metadata can differ. A re-import of the same occurrence should keep its existing ID.

The consolidated page uses `r25_unit` as the primary placement and `exam` to select the section. Accepted examination values are `QBank`, `Mid1`, `Mid2` and `EndSem`. Include source filename and page for new records. Use null for unavailable exam dates, regulation or marks, and retain partial dates at the supplied precision. The existing `cross_reference` array exposes secondary unit references. Verify unmapped or unclassified records before expecting the site to display them. Existing PPS question sets are independent resources.

`faqs.json` references occurrences by ID. Each group should have an ID that remains stable, at least two distinct source papers in the same mapped unit, and substantively equivalent prompts. The first ID supplies the display wording. Evidence links show the original variants, marks and metadata in their exam sections. FAQ coverage is provisional and limited to the papers reviewed.

Published answer coverage is calculated from the current question inventory. Unmapped occurrences show “Answer pending.” Published answers are stored separately from the original question wording.


## Batch 2 coverage

The collection contains 173 occurrences across nine distinct papers (three mids and six end-semester papers). The five Batch 2 papers contribute 110 occurrences. The full R25 unit counts for Units 1–5 are 47, 40, 32, 31 and 23 respectively.

`source-register.json` preserves the five Batch 2 source identities and checksums. All five hashes match the independent PPS exam-prep catalog. The January 2025 common-branch versions are one paper. Records cite the canonical `2024_PROGRAMMING FOR PROBLEM SOLVING.pdf`, with both pages retained for Part B Q3b. The existing January 2026 common paper (25ES1CS101) and the AE paper (25ES1DS101) are distinct.

All 19 FAQ proposals were reviewed. The 3 existing group IDs and their original evidence were retained, and 16 groups were added. The array declaration group omits the broader question that also asks how to access array elements. The structures-versus-unions group omits the question that separately requires an explanation of memory allocation. Both occurrences remain available in their exam sections.

R25 placements and secondary unit references reproduce the supplied editorial mappings. The official R25 syllabus lists storage classes in Unit 3, while the packet places its two storage-classes occurrences in Unit 1. GCD is filed with loops in Unit 2. The computer-system prompt is introductory coverage in Unit 1. General C library functions belong to Unit 3, with string-specific functions in Unit 2. The ZIP contains supplied transcriptions and review views. Independent visual comparison requires the source PDFs.

From the repository root, run `python3 scripts/tools/import_pps_pyq_batch2.py /path/to/extracted-batch` to replay the import. The importer checks the source catalog for paper aliases, rejects conflicts and appends only missing occurrences and FAQ evidence.


## Teacher-led answer pilot

`answer-pilot.json` is the canonical answer and cross-reference dataset. Each
answer has a stable key, shared study answer blocks, coverage, correction and
verification status. Its occurrence bindings reference IDs in `questions.json`.
An occurrence can select a mark-specific block variant and declare a matching
legacy page and permanent anchor under `views`. The consolidated FAQ uses the
answer of its displayed occurrence and keeps the individual paper links.

To add coverage, audit the source text and original PDF pages before editing an
answer. Add an occurrence for an equivalent prompt to the existing answer's
bindings. Give a distinct answer its own key and record any mark-specific
additions under `variants`. Record supplementary blocks and technical
clarifications separately. Use each topic's permanent index ID and enter the
exact PDF page numbers for that citation. Set `related: false` on a secondary
citation when the question already appears under an appropriate nearby topic.
A suggested answer can use `coverage: "not-covered"` and an empty reference list.

The renderer derives both link directions from these bindings. Existing legacy
views can opt in by loading `pps-teacher-answers.js` after `study-ui.js` and before
`exam-prep.js`. Keep the existing question and paper data intact. For an added PYQ
with no approved answer, only the occurrence and any verified FAQ evidence need
updating. Answer-data changes render on both notes views without rebuilding
their HTML. Rebuild when the canonical notes HTML itself changes.

Run these checks from the repository root:

```sh
python3 scripts/tools/verify_pps_teacher_answers.py
python3 scripts/tools/build_pps_teacher_notes.py --check
```

See the [pilot audit](../audits/teacher-answer-pilot.md) for the selection,
coverage, correction and compilation records.

See the [Unit 1 completion audit](../audits/unit-1-teacher-answers.md) for the complete coverage inventory, technical clarifications and verification results.
See the [Unit 2 completion audit](../audits/unit-2-teacher-answers.md) for its inventory, coverage and C17 verification.

See the [Unit 3 completion audit](../audits/unit-3-teacher-answers.md) for its inventory, coverage and C17 verification.

See the [Unit 4 completion audit](../audits/unit-4-teacher-answers.md) and the [incremental batch workflow](../README.md#incremental-question-and-answer-batches).

See the [Unit 5 completion audit](../audits/unit-5-teacher-answers.md) and the
[consolidated first-pass audit](../audits/teacher-answers-first-pass.md).

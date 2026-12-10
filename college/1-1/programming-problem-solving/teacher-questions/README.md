# PPS Teacher-led Answered Questions

`questions.json` is the canonical set of paper occurrences for the consolidated unit-wise page. The initial 63 records are an unchanged import of `PPS_Batch1_Master.json`. Preserve occurrence IDs, original wording (including code fences and indentation), marks, source metadata and R25 mappings. Append each new occurrence once, using a stable unique ID. A repeated prompt on a different paper is a separate occurrence because its source metadata can differ. A re-import of the same occurrence should keep its existing ID.

The consolidated page uses `r25_unit` as the primary placement and `exam` to select the section. Accepted examination values are `QBank`, `Mid1`, `Mid2` and `EndSem`. Include source filename and page for new records. Use null for unavailable exam dates, regulation or marks, and retain partial dates at the supplied precision. The existing `cross_reference` array exposes secondary unit references. Verify unmapped or unclassified records before expecting the site to display them. Existing PPS question sets are independent resources.

`faqs.json` references occurrences by ID. Each group should have an ID that remains stable, at least two distinct source papers in the same mapped unit, and substantively equivalent prompts. The first ID supplies the display wording. Evidence links show the original variants, marks and metadata in their exam sections. FAQ coverage is provisional and limited to the papers reviewed.

The renderer shows answers as pending. Batch 1 supplies no teacher answer provenance. Keep future answer content and its provenance separate from the source question wording.


## Batch 2 coverage

The collection contains 173 occurrences across nine distinct papers (three mids and six end-semester papers). The five Batch 2 papers contribute 110 occurrences. The full R25 unit counts for Units 1–5 are 47, 40, 32, 31 and 23 respectively.

`source-register.json` preserves the five Batch 2 source identities and checksums. All five hashes match the independent PPS exam-prep catalog. The January 2025 common-branch versions are one paper. Records cite the canonical `2024_PROGRAMMING FOR PROBLEM SOLVING.pdf`, with both pages retained for Part B Q3b. The existing January 2026 common paper (25ES1CS101) and the AE paper (25ES1DS101) are distinct.

All 19 FAQ proposals were reviewed. The 3 existing group IDs and their original evidence were retained, and 16 groups were added. The array declaration group omits the broader question that also asks how to access array elements. The structures-versus-unions group omits the question that separately requires an explanation of memory allocation. Both occurrences remain available in their exam sections.

R25 placements and secondary unit references reproduce the supplied editorial mappings. The official R25 syllabus lists storage classes in Unit 3, while the packet places its two storage-classes occurrences in Unit 1. GCD is filed with loops in Unit 2. The computer-system prompt is introductory coverage in Unit 1. General C library functions belong to Unit 3, with string-specific functions in Unit 2. The ZIP contains supplied transcriptions and review views. Independent visual comparison requires the source PDFs.

From the repository root, run `python3 scripts/tools/import_pps_pyq_batch2.py /path/to/extracted-batch` to replay the import. The importer checks the source catalog for paper aliases, rejects conflicts and appends only missing occurrences and FAQ evidence.

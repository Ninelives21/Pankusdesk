# PPS Teacher-led Answered Questions

`questions.json` is the canonical set of paper occurrences for these unit pages. The initial 63 records are an unchanged import of `PPS_Batch1_Master.json`. Preserve occurrence IDs, original wording (including code fences and indentation), marks, source metadata and R25 mappings. Append each new occurrence once, using a stable unique ID. A repeated prompt on a different paper is a separate occurrence because its source metadata can differ. A re-import of the same occurrence should keep its existing ID.

The unit pages use `r25_unit` as the primary placement and `exam` to select the section. Accepted examination values are `QBank`, `Mid1`, `Mid2` and `EndSem`. Include source filename and page for new records. Use null for unavailable exam dates, regulation or marks, and retain partial dates at the supplied precision. The existing `cross_reference` array exposes secondary unit references. Verify unmapped or unclassified records before expecting the site to display them. Existing PPS question sets are independent resources.

`faqs.json` references occurrences by ID. Each group should have an ID that remains stable, at least two distinct source papers in the same mapped unit, and substantively equivalent prompts. The first ID supplies the display wording. Evidence links show the original variants, marks and metadata in their exam sections. FAQ coverage is provisional and limited to the papers reviewed. The first groups compare C program structure, one- and two-dimensional array declarations and initialisation, and the categories of functions.

The renderer shows answers as pending. Batch 1 supplies no teacher answer provenance. Keep future answer content and its provenance separate from the source question wording.

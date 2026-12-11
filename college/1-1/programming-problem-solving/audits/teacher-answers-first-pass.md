# PPS first answering pass audit

This report covers the currently integrated consolidated inventory of **173 examination occurrences from 9 distinct papers**. Future imports can add pending occurrences to any unit. The standalone question banks retain their own inventories.

| Unit | Occurrences | Answered | Pending | Canonical answers | Shared answers | Reuse beyond first binding | Full | Partial | Uncovered | Supplementary | Technical clarifications | Verified C programs | FAQ groups | Unresolved references |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 47 | 47 | 0 | 41 | 5 | 6 | 31 | 14 | 2 | 14 | 24 | 9 | 2 | 0 |
| 2 | 40 | 40 | 0 | 29 | 6 | 11 | 24 | 15 | 1 | 15 | 15 | 16 | 5 | 0 |
| 3 | 32 | 32 | 0 | 24 | 7 | 8 | 24 | 8 | 0 | 8 | 18 | 10 | 5 | 0 |
| 4 | 31 | 31 | 0 | 23 | 4 | 8 | 28 | 3 | 0 | 3 | 21 | 13 | 5 | 0 |
| 5 | 23 | 23 | 0 | 20 | 2 | 3 | 15 | 8 | 0 | 8 | 16 | 5 | 2 | 0 |
| Total | 173 | 173 | 0 | 137 | 24 | 36 | 122 | 48 | 3 | 48 | 94 | 53 | 19 | 0 |

Coverage, supplement and clarification columns count occurrences. Program counts refer to complete executable examples. The marked examples in Units 1–4 retain their previously reviewed results; the Unit 5 examples were recompiled from their published blocks. See the [Unit 1](unit-1-teacher-answers.md), [Unit 2](unit-2-teacher-answers.md), [Unit 3](unit-3-teacher-answers.md), [Unit 4](unit-4-teacher-answers.md) and [Unit 5](unit-5-teacher-answers.md) audits.

The original question dataset, exam metadata, notes transcription, anchors and Units 1–4 answer records compare equal to main. All five generated notes show the same Related Questions destinations as their sections in the complete notes. Chromium verified the bindings, FAQ counts, expanded answer links, unique IDs and ScrollSpy at 1440 px and 390 px, and checked printed Unit 5 questions and notes.

## Isolated incremental tests

| Scenario | Observed result |
| --- | --- |
| Duplicate archive source | The Batch 2 importer rejected a catalog-listed supplementary copy presented under another paper ID. The question, FAQ and answer files in the fixture were byte-for-byte unchanged. |
| New occurrence with the same wording | A reviewer-added binding reused the existing C program structure answer. Its new distinct paper increased the FAQ numerator and denominator once. |
| Equivalent wording | A differently phrased break-versus-continue prompt reused the existing answer after review. |
| Mark or technique differences | The reviewed ten-mark recursive Fibonacci occurrence selected the explanation variant. A nonrecursive requirement with the same topic stayed separately pending. |
| New question and completion | A new fgets prompt rendered pending before adding a new answer and provenance. Temporary additions in all five units updated the inventory and the browser counts for previously completed units. |
| Reciprocal links | The new fgets answer linked to the exact topic, and both the complete and Unit 5 notes linked back to its expanded card. |
| Idempotence | A reconstructed Batch 2 import added its 110 records once. A second import added zero and left all files unchanged. Two inventory runs produced identical output. Staged bindings preserved earlier answer blocks and occurrence records. |

The test inventory, files and bindings existed only in temporary fixtures. The Batch 2 importer covers its known batch; future source sets still need reviewed ingestion. See the [PPS workflow](../README.md#incremental-question-and-answer-batches).

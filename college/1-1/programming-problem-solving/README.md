# PPS Teacher’s Class Notes

Edit the transcription and its unit sections in `teacher-class-notes.html`. Keep
`teacher-class-notes-topic-index.json` in sync when changing topic metadata,
and preserve published topic and PDF page anchors.

From the repository root, regenerate the five checked-in
`teacher-notes-unit-1.html` through `teacher-notes-unit-5.html` files and commit
them with the source changes.

```sh
python3 scripts/tools/build_pps_teacher_notes.py
python3 scripts/tools/build_pps_teacher_notes.py --check
```

The college PR workflow checks that the generated files are current. GitHub
Pages serves them as static HTML. Each unit uses the matching section of the
complete notes, including unit-specific fragments of split PDF pages. It reuses
the same diagram URLs and the same fragment IDs. Continuation links stay within
the unit when the exact target anchor exists there and open the complete notes
when it belongs to another unit.

The [teacher-led answer pilot](teacher-questions/README.md#teacher-led-answer-pilot)
uses the stable topic IDs to render Related Questions in the complete notes and
unit views. Notes-to-question links and answer provenance are generated from the
same canonical mappings.

## Incremental question and answer batches

1. **Ingest question evidence.** Add reviewed occurrences to
   `teacher-questions/questions.json` using stable question IDs. Preserve the
   printed wording, marks, paper references and R25 classification. Keep the
   corresponding source records in `teacher-questions/source-register.json`.
   The Batch 2 importer uses the archive catalog and checksums to recognize
   duplicate copies and replay its own input idempotently. It is specific to
   its known Batch 2 source set. Review a new batch's identity and provenance
   before adapting the importer or using a reviewed import for that batch.
2. **Review answer candidates.** Run the inventory command below. It reports
   current completion and pending occurrences across all units. Candidates are
   existing bindings with matching wording or topic metadata in the same unit.
   Compare required steps, example inputs, marks and programming technique
   before reusing one. A hint never creates a binding, and absence of a hint
   still warrants a search of the existing answers.
3. **Bind or write.** In `teacher-questions/answer-pilot.json`, add each new
   permanent question ID once under an equivalent approved answer, optionally
   selecting a mark-specific variant. Add a new answer key only when the
   existing answer cannot serve the prompt. Include coverage, exact page
   citations, any supplementary blocks or corrections and verification
   evidence. Preserve previous answer blocks and occurrence bindings. Reverse
   links are derived from the same references and appear in both notes views.
4. **Review FAQ evidence.** Append only genuinely equivalent occurrences to
   `teacher-questions/faqs.json`. Keep the displayed first occurrence stable
   when it still represents the group. The frequency uses distinct canonical
   `paper_id` values, or the recorded source for older rows without one.
   Resolve aliases at ingestion and use one canonical paper identity for
   copies or supplementary duplicates. QBank items do not increase examination
   frequency.
5. **Verify and review.** Use `--require-complete` with whichever units the PR
   claims to finish. The default verifier checks mapping, document and FAQ
   integrity while allowing unanswered inventory from a legitimate new import.
   Compile every complete C program and record sample and boundary cases.
   Check both notes views and relevant exam/FAQ links on desktop and mobile.

```sh
python3 scripts/tools/verify_pps_teacher_answers.py --inventory
python3 scripts/tools/verify_pps_teacher_answers.py --require-complete 1 2 3 4
python3 scripts/tools/build_pps_teacher_notes.py --check
```

The inventory and validators are read-only. An unchanged inventory produces
the same pending list and creates no records. Answer-only changes appear in
both notes views on the next page load. Regenerate the unit HTML only when
the canonical notes HTML changes.

### First-pass baseline

The first answering pass covers the currently integrated consolidated
inventory. See the [five-unit completeness audit](audits/teacher-answers-first-pass.md)
and the [Unit 5 verification report](audits/unit-5-teacher-answers.md).
As each new source batch is staged, start with `--inventory`, review the
candidate matches and verify the relevant units again. To reproduce the
first-pass completion check on the baseline inventory, run:

```sh
python3 scripts/tools/verify_pps_teacher_answers.py --inventory --require-complete 1 2 3 4 5
```

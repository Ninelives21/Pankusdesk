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

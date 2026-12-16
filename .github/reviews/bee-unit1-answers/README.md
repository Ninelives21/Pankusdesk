# BEE Unit 1 answer audit

25 original exam occurrences, 10 Mid 1 and 15 End Sem. The seven existing FAQ topics retain their original occurrence links. QBank and Mid 2 remain empty. All calculations and illustrative values are authored for these questions. The teacher links identify methods, not identical worked examples.

## Answer completeness and provenance

|ID|Marks|Teacher PDF pages|Verified coverage and result|
|---|---|---|---|
|M1-25-A-a|2 marks|3, 4, 5|R, L and C with SI units|
|M1-25-A-b|2 marks|10|KCL and KVL|
|M1-23-A-a|2 marks|10|KCL and KVL|
|M1-23-A-b|2 marks|3, 4|Physical effect, equations and units|
|M1-25-B-1|8 marks|11, 12, 13|Both transformations derived by terminal equivalence|
|M1-25-B-2|8 marks|10, 16, 17|16 V, 20/3 Ω, 48/29 A and 12/11 A downward|
|M1-23-B-1a|4 marks|14, 15|Statement, procedure and limitation|
|M1-23-B-1b|4 marks|11, 13|203/59 Ω|
|M1-23-B-2a|3 marks|9|Four controlled sources and gains|
|M1-23-B-2b|5 marks|10, 16, 17|48/29 A downward|
|E-26BEE-A-a|2 marks|14|Statement and application|
|E-26BEEE-A-a|2 marks|10|KCL and KVL|
|E-25-A-a|2 marks|16, 17|Statement and port quantities|
|E-24JAN-A-a|2 marks|10|KCL and KVL|
|E-26BEE-B-1a|5 marks|Textbook only|Modern uses and five engineering branches|
|E-26BEE-B-1b|5 marks|10|Both laws with signed node and loop examples|
|E-26BEE-B-2|10 marks|10, 16, 17|32 V and 8 Ω, open port and short-circuit check|
|E-26BEEE-B-1a|5 marks|6, 8, 9|Independent, practical and controlled models|
|E-26BEEE-B-1b|5 marks|11|Four parallel branches per row, three rows in series|
|E-26BEEE-B-2|10 marks|10, 16, 17|30 V, 4 Ω and 3 A downward|
|E-25-B-1a|5 marks|10|Both laws with signed node and loop examples|
|E-25-B-1b|5 marks|11, 13|14090/99 Ω|
|E-25-B-2|10 marks|11, 14, 15|25/26 + 30/26 = 55/26 A downward|
|E-24JAN-B-1|10 marks|3, 11|55 Ω total, 1 A downward|
|E-24JAN-B-2|10 marks|10, 11, 14, 15|6/7 + 24/7 = 30/7 A downward|

## Provenance checks

Compared the original 17-page PDF, its page-numbered transcription and the academic correction callouts. Pages 3–5 cover R, L and C. Pages 6, 8 and 9 cover independent and controlled sources. Page 10 supplies the junction and loop diagrams. Page 11 covers reduction. Pages 11–13 use the corrected incident-side products and opposite-arm denominators. Pages 14–15 supply the signed superposition procedure. Pages 16–17 supply open-port voltage, source suppression and the corrected port law. Original teacher examples with errors are not used as exam results.

- E-26BEE-B-1a uses Textbook Notes u1-electrical-energy and the corresponding KB Unit 1 section 1. The teacher’s p. 1 covers energy sources, so no teacher attribution or backlink was added for this question.
- E-26BEEE-B-1a supplements the teacher source symbols with the practical models in Textbook Notes u1-sources.
- E-26BEE-B-1b and E-25-B-1a share the same illustrative values on the teacher’s node and loop diagrams. Four short Kirchhoff prompts share one statement. Other worked values come from the exam figures.

## Independent numerical verification

Rebuilt the original circuits from all ten exam crops. The companion script uses exact rational nodal equations with SymPy. Run python3 verify-circuits.py from this folder.

- M1-25 B2 and M1-23 B2b retain separate 8 Ω and 2 Ω edges and both positive source terminals. The open port is 16 V. The 3 Ω load gives 48/29 A and the additional 8 Ω case gives 12/11 A.
- Injecting 1 A through each original bridge gives 203/59 V and 14090/99 V including the latter’s external 20 Ω and 80 Ω. No delta reduction used in this check.
- For the January 2026 BEE and BEEE ports the independent open-voltage and short-current pairs are (32 V, 4 A) and (30 V, 7.5 A). Their ratios give 8 Ω and 4 Ω. The latter feeds 3 A into 6 Ω. BEE B2 shows no load, so only the equivalent and conditional load relation are determined. The 8 Ω test load in the script is a verification case only.
- Retaining all 12 symbolic edges in BEEE B1b under 1 A yields one quarter of the sum of the row resistances.
- Both batteries active give 55/26 A in the 7 Ω branch. Solving all six resistors with 110 V gives 1 A in the 50 Ω branch. The January 2024 B2 longer upper plate is positive. Separate and simultaneous drives give 6/7, 24/7 and 30/7 A downward.
- No missing essential figures or unresolved numerical discrepancies identified. The diagram convention and unspecified load above are retained explicitly.

## Screenshots

[Mid 1 desktop](desktop-mid1.png) · [Mid 1 mobile](mobile-mid1.png)

[Desktop answer](desktop-answer.png) · [Mobile answer](mobile-answer.png) · [Desktop related questions](desktop-related.png) · [Mobile related questions](mobile-related.png)

[Desktop calculation](desktop-calculation.png) · [Mobile calculation](mobile-calculation.png)

## Browser and scope verification

Chromium at 1440 and 390 px rendered 250 Unit 1 MathJax expressions without math errors or page-level horizontal overflow. Checked all 49 page citations against the 49 reverse links, all FAQ targets, original images and both textbook topic IDs. Followed E-26BEE-B-2 to page 10 and returned to the expanded question. Also followed M1-25-A-b to page 10 and back on desktop and mobile. Both supplementary textbook topics have return links. The textbook page uses the same relative base as the questions page for GitHub Pages.

Compared all question summaries with the merged source. The FAQ block and Units 2–5 are byte-identical. Removing the new Related questions blocks reproduces the original Unit 1 Teacher’s Notes exactly. No changes to source assets, homepage or shared scripts.

# BEE Unit 3 · Source audit

Compared in PDF order. The text uses typeset punctuation and spacing. Pages 6 and 7 each have their own text and four separate drawings. Counts exclude inline math from the display column. See the separate review for technical discrepancies.

| PDF | Material checked | PNGs | Display equations | Editorial notes |
|---|---|---:|---:|---:|
| 01 | Introduction, construction, AC supply, mutual induction, EMF equations, ratio and key points | 2 | 6 | 1 |
| 02 | Sinusoidal flux, instantaneous EMF, maximum and RMS EMF, primary and secondary equations | 2 | 12 | 0 |
| 03 | Exact and approximate circuits, no-load current components, core loss and magnetizing reactance, EMF and flux relations, ratio | 3 | 10 | 4 |
| 04 | Assumptions, construction, EMF equations, transformation/current ratios, phasor diagram | 2 | 7 | 2 |
| 05 | Practical model, exact equivalent circuit, elements, primary-referred parameters and uses | 3 | 3 | 1 |
| 06 | Exact circuit, referring secondary quantities, removing windings, combining series elements, neglecting shunt branch, final expressions and uses | 4 | 8 | 3 |
| 07 | Near-repeat of p. 6 with distinct drawings and wording; preserve separately | 4 | 8 | 2 |
| 08 | Exact circuit, referring primary quantities, removing windings, combining series elements, neglecting shunt branch, final expressions and uses | 4 | 9 | 2 |
| 09 | Simplified circuit, phasor diagram, derivation, regulation definition and primary quantities | 2 | 8 | 6 |

26 PNG crops. Each decoded PNG matched the original JPEG rectangle pixel for pixel.

## Validation and scope

- The source covers transformers for SA-1 only. All nine PDF sections were compared with the JPEGs. The unfilled date field on p. 7 is stationery. The two sets of primary-referred circuits are independently cropped. Tight rectangular boundaries preserve nearby ink where labels and text overlap in height.
- The Unit 3 asset directory contains the unchanged PDF, figure-manifest.json and 26 u3-prefixed PNG files. The manifest records the PDF checksum, source paths, native coordinates and figure descriptions. The linked PDF matched the supplied file byte for byte.
- Chromium checked all nine topic labels, destinations and active states at 1400 × 955 and 390 × 844. It rendered 307 math expressions without MathJax errors. There was no page-wide horizontal overflow. A4 printing produced 27 sheets with all nine source sections. The print numbers differ from the original PDF references.
- Local GitHub Pages simulation checked the /Pankusdesk/ project prefix, Unit 1–3 card destinations, Unit 3 availability text, all images and Short Notes under Other Resources. Cards without a dedicated destination are inactive. Only BEE uses the teacherUnits configuration in this checkout.
- The Unit 3 changes add teacher-notes-unit-3.html, assets/teacher/teacher-notes/unit-3/ and this review directory. The existing BEE index-resources.json gains the Unit 3 destination and status. The teacher card block in scripts/new/subject-home.js no longer falls back to Short Notes. No Unit 1 or 2 content, other subject pages or shared styles changed relative to PR #98.
- All three repository validators passed, along with node --check scripts/new/subject-home.js. The overlapping homepage entries from PR #98 were reconciled on the Unit 3 branch.

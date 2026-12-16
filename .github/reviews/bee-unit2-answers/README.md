# Unit 2 · Steady State AC Circuits

All 9 Mid 1 and 15 End Sem occurrences have answers. The eight FAQ topics retain their exam frequencies and link to the same answers. QBank and Mid 2 have no supplied questions.

## Answer coverage and verified sources

|Question|Marks as printed|Teacher PDF pages|Answer or result|
|---|---|---|---|
|M1-25-A-c|2 marks|2|Period and frequency with units|
|M1-25-A-d|2 marks|10, 11, 12|Three original voltage-reference phasors|
|M1-23-A-c|2 marks|5, 6, 7|Definitions and sinusoidal values|
|M1-23-A-d|2 marks|8, 9, 16|45° phase difference, 0.707 lagging|
|M1-25-B-3|8 marks|5, 6, 7|Half-cycle mean and RMS integrals, both factors|
|M1-25-B-4|8 marks|2, 6, 13, 16|49.975 Hz, 8.0274 Ω, 0.6229 lag, 38.743 A peak, 136.98 and 172.04 V, 3.752 kW, 4.713 kvar|
|M1-23-B-3a|4 marks inline · 3 marks in margin|6|RMS from heating equivalence|
|M1-23-B-3b|4 marks inline · 3 marks in margin|2|0 V and −202.25 V assuming a rising zero crossing|
|M1-23-B-4|8 marks|2, 6, 13, 16|49.975 Hz, 9.3071 Ω, 0.5372 lag, 2.263 kW, 3.552 kvar|
|E-26BEE-A-b|2 marks|16|Watts versus var and signs|
|E-26BEEE-A-b|2 marks|16|Power ratio and mean real power|
|E-25-A-b|2 marks|5, 6|RMS, signed and half-cycle means|
|E-24JAN-A-b|2 marks|15|RLC triangle by scaling original voltage phasors|
|E-26BEE-B-3|10 marks|10, 11, 12, 15|KVL to phasor impedance, current and limiting cases|
|E-26BEE-B-4|10 marks|17, 18, 19|Balanced star and delta, magnitudes and angles|
|E-26BEEE-B-3a|5 marks|3, 6, 13, 16|3 + j7.5 Ω, 1.751 A RMS, 2.476 A peak, 0.3714 lagging|
|E-26BEEE-B-3b|5 marks|6, 7|Peak factor √2|
|E-26BEEE-B-4|10 marks|17, 18|Star derivation with neutral and phase impedance|
|E-25-B-3a|5 marks|17, 18|Star phasor subtraction and line current|
|E-25-B-3b|5 marks|5, 6, 7|Half-cycle and RMS integrals, form and peak factors|
|E-25-B-4|10 marks|15, 16|8.520 A, 0.2982 leading, 80.30 and 271.20 V, 508.13 W, −1626.47 var, 1704 VA|
|E-24JAN-B-3a|5 marks|17, 18|Star voltage and 30° lead|
|E-24JAN-B-3b|5 marks|17, 19|Delta current by KCL and 30° lag|
|E-24JAN-B-4|10 marks|14, 16|25 Ω, 58.36 μF, 0.4167 leading|

## Source review

The original PDF has 19 pages. Each answer links to the relevant original pages and to the corrected HTML topics. The 56 reciprocal pairs cover 17 topics. No supplementary sources were required. Exam figures and input values come from the papers. Numerical working is independently authored.

- Pages 2–9 support phase, waveform definitions and integrals. The full-cycle signed mean is distinguished from the rectified mean. Phase differences use voltage angle minus current angle.
- Pages 10–16 support component phasors, series impedance and power. The RC resultant points below the current axis. Apparent power is the magnitude of complex power.
- Pages 17–19 use positive sequence. The corrected delta voltage equals phase voltage. The square root of three factor applies to delta line current. The star line voltage leads its corresponding phase voltage by 30°.
- M1-23 B3b lacks an initial phase. Its numerical answers assume a rising zero crossing. The general phase-dependent values are also given. B3a and B3b retain both conflicting printed marks.
- E-24JAN A-b asks for an impedance triangle. Page 15 supplies a voltage triangle. Its sides are converted explicitly by dividing by current, with net vertical side XL − XC. A separately labelled RLC impedance crop was unavailable. No replacement drawing was created.

## Independent verification

Run `python3 verify-ac.py` in this directory. The checks sample a complete sine cycle for RMS, rectified average and power factor, evaluate both time samples, calculate complex current and conjugate power for the three RL and one RLC circuits, reconstruct the RC load, and verify all three line differences for both connections. All passed.

The original BEEE source reads 20 cos(300t) V with 3 Ω and 25 mH. The 20 V is peak. The two other RL problems retain 314 rad/s. The RLC solution includes negative reactive power and checks opposing component voltages.

## Browser and preservation checks

Chromium at 1440 and 390 px rendered 333 MathJax expressions with zero math errors. The mobile test used a simulated GitHub Pages prefix. Checked all FAQ targets and images, followed the BEEE B3a answer to page 13 and back, and verified that the returned question opened. All summaries, the FAQ block, other units and original notes content were compared against main. Only the shared introduction now also names Unit 2.

|Viewport|Original circuit|Worked answer|Related questions|
|---|---|---|---|
|Desktop|[Circuit](desktop-answer.png)|[Calculation](desktop-calculation.png)|[Notes](desktop-related.png)|
|Mobile|[Circuit](mobile-answer.png)|[Calculation](mobile-calculation.png)|[Notes](mobile-related.png)|

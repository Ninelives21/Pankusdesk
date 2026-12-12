# BEE Unit 1 · Academic review

These observations are separate from the transcription. Suggested readings depend on the connections and reference directions shown. Please confirm the intended circuits with the teacher.

## Pages 1–6

No material arithmetic discrepancies identified. On p. 4, “at instant switching … inductor opposes the current” is better stated as opposing a change in current. An existing current need not be zero. On p. 5, the integral for v(t) needs an integration constant if initial voltage is nonzero. A definite integral from t₀ to t should include v(t₀).

## Pages 7–10

- **07** — “Power remains the same in both forms” holds for the same load at the same terminals. Internal loss and source power need not agree. With an open load the series form dissipates zero while the parallel resistor carries the source current.
- **08** — The independent voltage source “delivers a fixed voltage” but the next bullet says “Voltage across the source can vary.” Change the latter to current for the ideal fixed-voltage model shown. The current-source graph marked infinite internal resistance has an unexplained dashed vertical line. Its horizontal I–V line already expresses zero conductance.
- **09** — “Dependent sources do not supply energy on their own” and “treated like independent sources” need qualification. An ideal controlled source can deliver power. Its control equation must remain in the analysis and it stays active during superposition. The table mixes capital I and lowercase i on controlling-current labels.
- **10** — The loop shows E and three resistor drops, but the example reads +V₁ − V₂ − V₃ = 0. For the clockwise traversal with passive drops, use E − V₁ − V₂ − V₃ = 0.

## Pages 11–13 · Transformations

- **11** — Both sets of transformation formulas agree with terminal equivalence. In the parallel reduction sketch, the lower rail has no explicit B label and B appears on the upper rail with A. Confirm B should be on the opposite rail.
- **12** — Equations (1)–(6) express the proper two-terminal comparisons when the third terminal is open. Equating one pair alone does not determine all three delta arms. The boxed result R_AB = (R_A + R_B)(R_A + R_C + R_B)/R_C and its two cyclic variants disagree with p. 11. For three 1 Ω star arms, p. 12 gives 6 Ω per delta arm, hence 4 Ω between two terminals instead of 2 Ω. Use S = R_A R_B + R_B R_C + R_C R_A and solve the three comparisons together. The arms AB, BC and CA are S/R_C, S/R_A and S/R_B, respectively.
- **13** — The delta column identifies a terminal resistance with a single branch. The other two branches form a second path. With D = R_ab + R_bc + R_ca, set P = R_ab(R_bc + R_ca)/D, Q = R_bc(R_ca + R_ab)/D and T = R_ca(R_ab + R_bc)/D. Equate these to the star sums. Then R_a = (P + T − Q)/2 = R_ab R_ca/D, with cyclic results for b and c. The source substitution for R_b uses (R_b + R_c)/2 and subsequently drops the factor 2 on R_ab. Neither follows from (1) and (4). The final product-over-sum formulas are correct despite those steps.

## Pages 14–15 · Superposition

- **14** — The source gives 4.4 Ω, 2.273 A and 0.667 A, totaling 2.940 A. With the current source open the 4 Ω branch ends in an open circuit. The downward contribution is 10/(2 + 6) = 1.25 A. With the voltage source shorted, 2 A passes through 4 Ω before dividing between 2 Ω and 6 Ω. The downward contribution is 2 × 2/(2 + 6) = 0.50 A. The drawn circuit therefore gives **1.75 A downward**. Check by the central node equation (V − 10)/2 + V/6 = 2, giving V = 10.5 V.
- **15** — Both expressions use D = R₁R₂ + R₂R₃ + R₃R₁. The first, V₁R₂/D, includes R₂ even though its branch is open. The second, I₂R₁/D, has units of A/Ω. The combined numerator adds unlike units. Using the external + and − marks (both bars inside the first reduced source look horizontal), take A positive. The contributions are V₁/(R₁ + R₃) and I₂R₁/(R₁ + R₃). Their sum agrees with the p. 14 check. Confirm the symbol polarity.

## Pages 16–17 · Thevenin

- **16** — The drawing puts 2 kΩ and 4 kΩ in series on the upper rail before terminal A. With the load removed there is no current, giving 10 V open circuit. Shorting the source gives 6 kΩ seen from A–B. The written 6.67 V and 1.33 kΩ are arithmetically correct for a different connection, with 4 kΩ across A–B as on p. 17. Confirm which circuit was intended.
- **17** — The divider and parallel resistance match the p. 17 drawing. Equation (2) follows algebraically from (1). Calling (1), V = E − IR_th, a direct KVL result for an arbitrary network assumes the terminal relation being proved. Justify it by linearity and superposition, using the open-circuit intercept and the resistance at the port with independent sources deactivated. Keep dependent sources active and use a test source if necessary. The upper equivalent source has two horizontal marks internally. The external polarity and the later equivalent drawing indicate positive at the top. The two divider formulas in steps 3–4 apply to the pictured circuit.

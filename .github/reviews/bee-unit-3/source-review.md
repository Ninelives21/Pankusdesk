# Unit 3 · Academic review of the SA-1 transformer notes

The original text, equations and drawings remain visible. The HTML labels corrections and convention-dependent clarifications separately. References below use the PDF page numbers.

## 01–02 · Flux and EMF

Page 1 states “Induced emf leads the flux by 90°.” Its dashed curve is consistent with a leading voltage. Page 2 explicitly uses e = −N dφ/dt. For φ = φₘ sin ωt, differentiation gives −Nωφₘ cos ωt = Nωφₘ sin(ωt − 90°). Under this polarity the EMF **lags by 90°**. Reversing the reference reverses the sign. The diagrams have been preserved. The RMS coefficient 2π/√2 rounds to 4.44. The ideal ratio of RMS values is consistent. Galvanic isolation assumes the separate windings shown.

## 03 · No-load current and voltage

- The source writes I₀ = Iw + jIm while stating that Im lags V₁. Taking V₁ real and positive component magnitudes with the usual positive-angle convention gives I₀ = Iw − jIm. The scalar projection formulas are consistent when φ₀ is the positive lag magnitude.
- Figure 3 places V₁ upward, Iw rightward and Im downward. The latter two therefore appear 90° and 180° behind V₁. Iw should be aligned with V₁, Im rightward and I₀ their vector sum. The marked angle appears referenced to the downward axis. The text’s lag is measured from V₁.
- Figure 1 retains the ideal winding ratio despite the “referred to primary side” caption. With the secondary open, the excitation branch is on the primary. Figure 2 neglects primary drops. This is also the approximation used when computing R₀ and Xₘ from supply voltage.
- V₁ = E₁ + I₀(R₁ + jX₁) uses E₁ as the winding voltage drop. With the page 2 induced counter-EMF reference the sign reverses. V₁ ≈ E₁ describes magnitudes. E₂/E₁ equals N₂/N₁, while V₂/V₁ only approaches that ratio with negligible drops.

## 04 · Ideal model

K = N₁/N₂ here is the reciprocal of k on pages 1 and 3. The current ratio I₁/I₂ = 1/K agrees with conservation of apparent power in the ideal model. The phasor text says both voltages lag flux by 90°. The arrows point in opposite directions, one leading and one lagging. With page 2’s reference the applied primary voltage balances the induced counter-EMF. The intended secondary polarity is unresolved because no unambiguous dot convention is supplied. Do not infer a unique terminal phase relation from this sketch.

## 05 · Model and referral

The secondary arrows point into the transformer. This is a valid reference if the associated signs are consistent. In the exact diagram I₀ is marked on the ideal-transformer wire. Excitation current belongs to the shunt branch and is the phasor sum of the core-loss and magnetizing currents. With a = N₁/N₂, secondary impedances referred to the primary are multiplied by a². The referred drawing retains the excitation tap between the two winding impedances, as required for exact referral within this model.

## 06–07 · Separate primary-referred drawings

On p. 6 the initial I₂ arrow is leftward and the referred arrow is rightward. On p. 7 the initial arrow points right. Use a common direction when comparing signed currents. Both pages show the excitation branch across the supply in step 4. Moving it from the intermediate node is an approximation because it changes the voltage driving excitation. Before that move the two winding impedances carry different currents. In step 4 the incoming arrow marked I₀ should be total I₁. The outgoing current in the referred network is I₂′, including where p. 7 omits the prime. Omitting the shunt branch in step 5 further neglects excitation and core loss. Include iron loss separately in an efficiency calculation. Both sets of final impedance expressions check.

## 08 · Secondary referral

Dividing primary impedances, including R꜀ and Xₘ, by a² is correct. The equivalent source is V₁/a. The drawing uses V₂ at the supply position, which should be distinguished from the loaded terminal voltage. In step 4 the shunt tap is between the combined resistance and reactance. This would give them different currents. In the usual approximation, put the shunt branch across the referred supply before combining the series terms. The load marked Z′L in step 4 remains the actual secondary load ZL, as in steps 3 and 5. The input arrow cannot be identified with the load current while excitation is retained.

## 09 · Regulation at lagging power factor

1. The legend calls E₂ the reference, whereas the phasor construction uses horizontal V₂. Use V₂ for the angular reference and distinguish it from a percentage base. The small construction letters and right-angle marks are retained as drawn. Use the endpoints of V₂ and E₂ to identify the net series drop.
2. The scalar equation E₂ − V₂ = I₂(R₀₂ cos φ + X₀₂ sin φ) omits the transverse drop. In the simplified series model let A be the right-hand side and B = I₂(X₀₂ cos φ − R₀₂ sin φ). The exact magnitude difference is √((V₂ + A)² + B²) − V₂. For small drops the first-order result is approximately A.
3. The first percentage uses the no-load base E₂. The next uses loaded V₂. The definitions differ even though the terminal and induced voltages coincide at no load in the simplified model. State the base when quoting a result.
4. With k = N₂/N₁, E₂ = kE₁ and the impedance factors k² are correct. The printed I₂ = kI₁ reverses the ideal current law. Equal apparent powers give I₂ = I₁/k in magnitude, using the primary load component if excitation is present.
5. Substituting these ratios in A/E₂ cancels k, giving I₁(R₀₁ cos φ + X₀₁ sin φ)/E₁. The printed V₁ denominator is consistent with the no-load base when V₁ ≈ E₁. For a loaded base the corresponding referred denominator is V₂/k.

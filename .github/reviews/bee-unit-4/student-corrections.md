# Unit 4 · Exam corrections

Page numbers refer to [Mrs. S. Poornima’s slides](../../../college/1-1/basic-electrical-engineering/assets/teacher/teacher-notes/unit-4/u4-original.pdf). See the [page-by-page review](source-review.md) for derivations and assumptions.

## Induction motors

- **pp. 3, 8** Self-starting describes starting torque. Current limiting and protection may still be needed. Power factor is low at light load. Treat the rotor market shares as unverified estimates.
- **pp. 15–17** Slip speed is Nₛ − N in rpm. Slip is s = (Nₛ − N)/Nₛ. At 50 Hz with four poles, Nₛ = 1500 rpm. At 1410 rpm slip is 6%. At 4% slip, the rotor speed is 1440 rpm.
- **pp. 18–22** Use standstill per-phase E₂ and X₂, constant flux and nₛ = Nₛ/60 in revolutions per second. Multiplying the two square roots on p. 19 gives the full denominator. The corrected torque is **T = 3sE₂²R₂ / {2πnₛ[R₂² + (sX₂)²]}**. Set s = 1 for starting torque. Page 22 needs a proportionality sign when the constant is omitted.
- **pp. 23–25** Zero torque at synchronous speed does not stop the rotor instantly. Torque varies approximately as s for sX₂ ≪ R₂ and as 1/s for sX₂ ≫ R₂. Peak slip is R₂/X₂ in this model. A motor may accelerate through the high-slip region during starting.

## Alternators and regulation

- **pp. 27–40** Mechanical power drives the rotor. DC excites the field. The stator delivers AC. EMF can exist without load current. Star and slip-ring excitation are common options. The phases are 120 electrical degrees apart.
- **pp. 41–49** Use per-phase RMS phasors with outward current, Eₐ = V + Iₐ(Rₐ + jXₛ). A stationary DC test avoids generated EMF. Follow machine-specific test limits. Page 47 correctly divides line voltage by √3 for star.
- **pp. 52–56** Use calibrated per-phase OCC and SCC values at the same field current. Zₛ = Eₒ꜀/Iₛ꜀ and **Xₛ = √(Zₛ² − Rₐ²)**. Percentage regulation is **100(|Eₐ| − |V|)/|V|**. For the single-phase example, 380/250 = 1.52 Ω and Xₛ ≈ 1.49 Ω.

## Synchronous and stepper motors

- **pp. 57–59** A conventional wound-field synchronous motor needs starting assistance on a fixed-frequency supply. The rotor field is fixed in the rotor frame. Magnetic locking occurs near synchronous speed.
- **pp. 62–65** Count steps from a known position and allow for missed steps. The 60° example is specific to this sequence. The illustration alone does not confirm clockwise motion.

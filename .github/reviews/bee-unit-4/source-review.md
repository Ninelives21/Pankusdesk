# Academic review · Alternating Current Machines

[Student corrections](student-corrections.md) · [Source checks](completeness.md)

The [KB topic index](../../../college/1-1/basic-electrical-engineering/kb/data/topics.json) identifies V. Ramesh Babu, Chapter 4, and the topic ranges below. These are related page ranges from the KB, not direct page citations for each inference. The EMF method and synchronous motor topics use the existing KB gap records u4-sync-impedance and u4-synchronous-motor. No full textbook or new textbook page claims are implied. Calculations, circuit readings and limiting cases were checked independently.

## Cross-resource findings

- **Unit 4 Q&A** in [textbook-questions.json](../../../college/1-1/basic-electrical-engineering/kb/data/textbook-questions.json). Qualified u4-es-03 because just past peak both denominator terms can be comparable. For example, at twice peak slip, dropping resistance overstates torque by 25%. Qualified u4-es-06 with the one-direction, no-missed-step assumption and known origin. The slip definitions, rotor-current method and alternator power direction checked out.
- **Short Notes** use distinct slip and slip speed, give both reactance inequalities, and label their own 30° step example. **Textbook Notes** give the proportional torque law, proper EMF percentage factor and common excitation. The separate 1420/1440 rpm source mismatch in exercise 4.1.5 is already marked. **Solved PYQs** distinguish slip from slip speed, recover 1440 rpm for 4% slip and give the high-slip inequality. No additional propagated errors identified.
- **Source versus extraction**. Rendered p. 41 groups the impedance. Page 47 includes the star radical. Both were dropped in text extraction. Page 54 visibly ends the radical bar early and omits the percentage multiplier. Unit 3’s transformer regulation base is a separate convention and was left alone.

## Unresolved source ambiguities

- Page 8 gives no population, date or source for the percentages.
- Page 25 includes a clipped mark at the extreme left of the native graphic. The labelled torque curve itself is retained.
- Page 54 does not establish whether the short radical was intentional. Page 56 establishes the intended numerical operation.
- Pages 64–65 do not establish the viewing direction and physical tracking of a unique rotor tooth. The original clockwise wording and illustration remain together with qualifications.

## Page checks

### p. 01 · Title and teacher attribution

**Checked** · Attribution and class match.
Teacher PDF

### p. 02 · Unit IV syllabus outline

**Checked** · Outline reproduced as supplied.
Teacher PDF

### p. 03 · Three-phase induction motor — introduction

**Correction · Starting and power factor**
A balanced three-phase supply gives starting torque without an auxiliary starting winding. A starter may still be needed to limit current and provide protection. Magnetising current makes power factor low at light load.
Babu · Ch. 4 topic index · pp. 186–188

### p. 04 · Rotating magnetic field

**Clarification · Field amplitude**
The constant $1.5\phi_m$ resultant assumes three equal sinusoidal fundamental fields displaced by 120 electrical degrees in space and time.
Babu · Ch. 4 topic index · pp. 188–194

### p. 05 · Speed of RMF and applications

**Checked** · 120 × 50 / 4 = 1500 rpm. Voltage does not enter.
Babu · Ch. 4 topic index · pp. 188–194

### p. 06 · Induction motor construction

**Checked** · Stationary winding and rotating shaft agree with cutaway.
Babu · Ch. 4 topic index · pp. 186–188

### p. 07 · Stator and rotor

**Checked** · Laminated core, slots and winding locations agree.
Babu · Ch. 4 topic index · pp. 186–188

### p. 08 · Squirrel cage versus slip ring rotor

**Clarification · Comparison limits**
The 95/5 split is an unsourced estimate. Rotor copper loss and efficiency depend on design, slip, external resistance and loading.
Babu · Ch. 4 topic index · pp. 186–188

### p. 09 · Rotor types — illustrations

**Checked** · End rings and external rotor connections distinguish the illustrations.
Babu · Ch. 4 topic index · pp. 186–188

### p. 10 · Induction motor test circuit

**Checked** · Meter connections and coupled load preserved as drawn.
Babu · Ch. 4 topic index · pp. 186–188

### p. 11 · Principle of operation — induction

**Checked** · Relative motion induces rotor EMF and a closed path permits current.
Babu · Ch. 4 topic index · pp. 188–194

### p. 12 · Principle of operation — flux interaction diagrams

**Checked** · Flux reinforcement and cancellation agree with the force sketch.
Babu · Ch. 4 topic index · pp. 188–194

### p. 13 · Principle of operation — torque

**Checked** · Into-page current in upward flux gives rightward force.
Babu · Ch. 4 topic index · pp. 188–194

### p. 14 · Stator and rotor — schematic

**Checked** · Three-phase input and mechanical shaft roles agree.
Babu · Ch. 4 topic index · pp. 188–194

### p. 15 · Slip

**Correction · Slip speed and slip**
Slip speed $N_s-N$ is in rpm. Fractional slip $s=(N_s-N)/N_s$ is dimensionless. At synchronous speed the rotating fundamental induces no rotor EMF or torque. An external drive can bring the rotor to or above this speed.
Babu · Ch. 4 topic index · pp. 188–194

### p. 16 · Effect of slip

**Clarification · Rotor quantities**
At rest, rotor frequency equals the supply frequency. Here $0\le s\le1$, $E_2$ and $X_2$ are standstill per-phase values and air-gap flux is assumed constant. $Z_{2r}$ denotes impedance magnitude.
Babu · Ch. 4 topic index · pp. 188–194

### p. 17 · Numerical problems

**Clarification · Numerical check**
Both have $N_s=120(50)/4=1500$ rpm. First, $(1500-1410)/1500=0.06=6\%$. Second, $1500(1-0.04)=1440$ rpm.
Babu · Ch. 4 topic index · pp. 188–194

### p. 18 · Torque equation — factors

**Correction · Running current**
The current alone is $I_{2r}$. The full product $\Phi I_{2r}\cos\phi_{2r}$ is proportional to torque. At fixed frequency, flux is proportional to induced EMF. Treating terminal voltage as $E_1$ neglects stator drops.
Babu · Ch. 4 topic index · pp. 195–197

### p. 19 · Torque equation — substitution

**Clarification · Impedance magnitude**
Here $Z_2$ means $|R_2+jsX_2|$ at slip $s$. Multiplying the two denominators gives $R_2^2+(sX_2)^2$.
Babu · Ch. 4 topic index · pp. 195–197

### p. 20 · Torque equation — final expression

**Correction · Intermediate denominator**
The two square roots multiply to the full radicand. With $I_2=sE_2/|Z_2|$, air-gap power is $3I_2^2R_2/s$ for $s>0$. Divide by $2\pi n_s$ to obtain $T=\frac{3sE_2^2R_2}{2\pi n_s[R_2^2+(sX_2)^2]}$. The final box agrees.
Babu · Ch. 4 topic index · pp. 195–197

### p. 21 · Starting torque

**Clarification · Standstill check**
Setting $s=1$ in the corrected torque equation gives the displayed starting torque with $n_s=N_s/60$ in revolutions per second.
Babu · Ch. 4 topic index · pp. 195–197

### p. 22 · Torque-slip characteristics — introduction

**Correction · Torque scale**
Use $T\propto sR_2/[R_2^2+(sX_2)^2]$. Equality requires the multiplier $3E_2^2/(2\pi n_s)$ in this model.
Babu · Ch. 4 topic index · pp. 195–197

### p. 23 · Low slip region

**Correction · Speed and low-slip limit**
At $s=0$ torque vanishes. Inertia keeps the rotor moving while losses or load slow it. Use $T\propto s$ only for $sX_2\ll R_2$. The slope has the sign of $R_2^2-s^2X_2^2$ and vanishes at $s_m=R_2/X_2$.
Babu · Ch. 4 topic index · pp. 195–197

### p. 24 · High slip region

**Correction · High-slip stability**
Use $T\propto1/s$ only for $sX_2\gg R_2$. Beyond the peak, a constant-load equilibrium is unstable. A motor can accelerate through this region when motor torque exceeds load torque. Stability requires net accelerating torque to decrease with speed near equilibrium.
Babu · Ch. 4 topic index · pp. 195–197

### p. 25 · Torque-slip characteristic curve

**Clarification · Curve labels**
OA and AB assume constant resisting torque and a peak inside the motoring range. The peak itself is the boundary.
Babu · Ch. 4 topic index · pp. 195–197

### p. 26 · Alternator — title

**Checked** · Three generator names retained in context.
Babu · Ch. 4 topic index · pp. 197–199

### p. 27 · Synchronous generator — diagram and video

**Correction · Generator terminals**
In generator operation the three-phase stator terminals deliver AC output. The prime mover supplies mechanical power and DC excites the rotor field. Read “Supply” on the stator as output.
Babu · Ch. 4 topic index · pp. 197–199

### p. 28 · Alternator — introduction

**Correction · Power conversion**
The diagram’s three-phase terminals are generator output. Alternators are a major source. Inverters and DC transmission also exist.
Babu · Ch. 4 topic index · pp. 197–199

### p. 29 · Generator versus alternator and uses

**Clarification · Frequency**
For $P$ poles, $f=PN_s/120$ with speed in rpm. Frequency is constant only at constant speed for fixed pole count. Automotive alternators commonly run at varying speed.
Babu · Ch. 4 topic index · pp. 197–199

### p. 30 · Synchronous generator — diagram

**Correction · Stator label**
The three-phase winding supplies the load. DC is field excitation and the rotor receives mechanical input.
Babu · Ch. 4 topic index · pp. 197–199

### p. 31 · Construction of alternator

**Correction · Construction options**
Star connection is common. Delta windings, different neutral grounding arrangements and brushless excitation are also possible.
Babu · Ch. 4 topic index · pp. 197–199

### p. 32 · Stator

**Checked** · Frame, core and armature slots identified.
Babu · Ch. 4 topic index · pp. 197–199

### p. 33 · Salient pole rotor

**Checked** · Four projecting poles with alternate polarity.
Babu · Ch. 4 topic index · pp. 197–199

### p. 34 · Cylindrical rotor

**Checked** · Distributed field slots shown on smooth rotor.
Babu · Ch. 4 topic index · pp. 197–199

### p. 35 · Alternator test circuit

**Checked** · DC motor drive and separate alternator excitation identified.
Babu · Ch. 4 topic index · pp. 197–199

### p. 36 · Alternator construction and comparison

**Clarification · Comparing the figures**
The upper diagram identifies the AC output and DC field input. The lower alternator’s three-phase leads are output in generating mode. The two constructions are typical examples.
Babu · Ch. 4 topic index · pp. 197–199

### p. 37 · Principle of operation — alternator

**Correction · Faraday’s law**
Changing flux linkage induces EMF, $e=-d\lambda/dt$. Current needs a closed circuit. The rotating-field arrangement is typical. Low field voltage reduces insulation requirements but does not determine mechanical inertia.
Babu · Ch. 4 topic index · pp. 197–199

### p. 38 · Practical alternator operation

**Correction · Electrical displacement**
EMF exists on open circuit. Current and output power require a load. A balanced winding gives 120° electrical separation, or one third of a period. Electrical angle equals mechanical angle times $P/2$.
Babu · Ch. 4 topic index · pp. 197–199

### p. 39 · Synchronous generator — excitation diagram

**Checked** · Two-pole excitation and stator coils distinguished.
Babu · Ch. 4 topic index · pp. 197–199

### p. 40 · Three-phase generated waveforms

**Clarification · Waveform axis**
The degree marks show electrical angle $\theta_e=360^\circ ft$ for time $t$ in seconds. One period spans 360°.
Babu · Ch. 4 topic index · pp. 197–199

### p. 41 · Voltage regulation — synchronous impedance method

**Clarification · Generator phasors**
For outward current use per-phase RMS phasors $\underline E_a=\underline V+\underline I_a(R_a+jX_s)$. The grouped expression above is correct. The EMF method approximates armature reaction and saturation and generally overestimates regulation at lagging power factor.
KB · EMF method · NPTEL, BIET and IARE

### p. 42 · Required tests

**Checked** · Resistance, OC and SC tests cover the required measurements.
KB · EMF method · NPTEL, BIET and IARE

### p. 43 · DC resistance test — circuit

**Checked** · Resistance measurement spans two star arms.
KB · EMF method · NPTEL, BIET and IARE

### p. 44 · DC resistance test — procedure

**Correction · Reason for standstill**
Keeping the machine stationary avoids rotational EMF. In star, the DC reading spans two phases, so $R_{dc,ph}=R_t/2$. AC loss corrections are separate empirical estimates. The given multiplier is machine-dependent.
KB · EMF method · NPTEL, BIET and IARE

### p. 45 · Open-circuit test — circuit

**Checked** · Field controlled separately, line voltages measured at open circuit.
KB · EMF method · NPTEL, BIET and IARE

### p. 46 · Open-circuit test — procedure

**Clarification · Test limit**
The 125% figure belongs to this example. Use the equipment ratings and instructor-approved limits for the actual test.
KB · EMF method · NPTEL, BIET and IARE

### p. 47 · Open-circuit characteristic

**Clarification · Star conversion**
The original radical is correct. For balanced star $E_{ph}=E_t/\sqrt3$ when $E_t$ is line voltage.
KB · EMF method · NPTEL, BIET and IARE

### p. 48 · Short-circuit test — circuit

**Checked** · Stator phases shorted through ammeters, field separately fed.
KB · EMF method · NPTEL, BIET and IARE

### p. 49 · Short-circuit test — procedure

**Clarification · Test limit**
The slide’s 150% is not a general operating limit. Ratings, permitted duration and supervised laboratory procedure govern the test.
KB · EMF method · NPTEL, BIET and IARE

### p. 50 · Short-circuit characteristic — procedure

**Checked** · Approximately linear SCC in the unsaturated test range.
KB · EMF method · NPTEL, BIET and IARE

### p. 51 · Short-circuit characteristic — graph

**Checked** · Armature current versus field current agrees with p. 50.
KB · EMF method · NPTEL, BIET and IARE

### p. 52 · Combined OCC and SCC

**Clarification · Graph readings**
At one field current A read B on the voltage scale and C on the current scale. Use phase values. A ratio of ruler lengths alone does not give ohms.
KB · EMF method · NPTEL, BIET and IARE

### p. 53 · Calculation of synchronous impedance

**Clarification · Current base**
Use $Z_s=E_{oc,ph}/I_{sc,ph}$ at the same field current and speed. In star, line current equals phase current.
KB · EMF method · NPTEL, BIET and IARE

### p. 54 · Reactance and voltage regulation formulas

**Correction · Reactance and percentage**
Use the calibrated phase readings at common excitation. Since $Z_s^2=R_a^2+X_s^2$, write $X_s=\sqrt{Z_s^2-R_a^2}$. The radical covers the entire difference. At unchanged speed and excitation, $\%VR=100(|E_a|-|V|)/|V|$ using loaded terminal voltage as base.
KB · EMF method · NPTEL, BIET and IARE

### p. 55 · Numerical problem — alternator

**Clarification · Test data**
Use the measured 380 V and 250 A at 15 A excitation. The 400 V nameplate value is not the open-circuit reading.
KB · EMF method · NPTEL, BIET and IARE

### p. 56 · Numerical solution

**Clarification · Numerical check**
Single phase requires no star conversion. $Z_s=380/250=1.52\,\Omega$ and $X_s=\sqrt{1.52^2-0.30^2}=1.4901\,\Omega$ to four decimal places.
KB · EMF method · NPTEL, BIET and IARE

### p. 57 · Synchronous motor — principle

**Clarification · Reference frame**
The DC field is fixed relative to the rotor and rotates with it in the stator frame.
KB · Synchronous motor · NPTEL

### p. 58 · Synchronous motor — magnetic locking

**Correction · Starting versus locking**
A conventional wound-field motor on fixed-frequency AC has zero average synchronous starting torque at rest. Damper windings or an auxiliary drive can bring it near synchronous speed for pull-in. A suitable variable-frequency drive can ramp the rotating field from low speed.
KB · Synchronous motor · NPTEL

### p. 59 · Synchronous motor — diagram and video

**Clarification · Supply diagram**
Three-phase AC feeds the stator. DC excites the rotor. The diagram shows the operating connections and omits starting arrangements.
KB · Synchronous motor · NPTEL

### p. 60 · Stepper motor — principle

**Checked** · Discrete alignment under sequenced excitation.
Babu · Ch. 4 topic index · pp. 199–200

### p. 61 · Stepper motor — construction diagram

**Checked** · Wound stator and toothed rotor identified.
Babu · Ch. 4 topic index · pp. 199–200

### p. 62 · Stepper motor — step angle and position

**Correction · Position from pulses**
For equal steps in one direction, $\theta=\theta_0+n\alpha$ requires a known initial position and no missed steps. Counting commands alone cannot verify actual position.
Babu · Ch. 4 topic index · pp. 199–200

### p. 63 · Sequential energization and magnetic alignment

**Clarification · Following the sequence**
The rotor must have enough torque and settling time to follow each commanded alignment.
Babu · Ch. 4 topic index · pp. 199–200

### p. 64 · Coil switching sequence

**Clarification · Direction and angle**
The stated 60° belongs to this example. Step size depends on geometry and drive sequence. Reversing the phase sequence reverses motion.
Babu · Ch. 4 topic index · pp. 199–200

### p. 65 · Stepper motor — alignment illustrations

**Clarification · Reading the arrows**
The arrows appear to go from up to upper left to lower left as viewed here. Coil polarity, viewing side and the rotor’s equivalent tooth positions make the stated clockwise shaft motion uncertain. Do not infer a universal direction or angle from the sketch.
Babu · Ch. 4 topic index · pp. 199–200

### p. 66 · Stepper motor — video and applications

**Checked** · Holding depends on excitation and load within available torque.
Babu · Ch. 4 topic index · pp. 199–200

### p. 67 · Stepper motor — application illustrations

**Checked** · All seven application captions paired with corresponding photos.
Babu · Ch. 4 topic index · pp. 199–200

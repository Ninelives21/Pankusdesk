# Unit 5 · Academic and electrical safety review

[Student list](student-corrections.md) · [Coverage](syllabus.md) · [Source inventory](completeness.md)

The teacher text and figures remain visible. The 23 academic corrections and 31 clarifications distinguish errors from qualifications and uncertainties. References identify related topics in the [KB](../../../college/1-1/basic-electrical-engineering/kb/data/topics.json), not direct quotations or endorsements of every calculation. Babu refers to V. Ramesh Babu, *Basics of Electrical Energy for Engineers*. The ELCB material uses the KB’s HESCOM and DGT records. The following checks address the largest discrepancies.

## Evidence and unresolved questions

- **Standards access.** The [source manifest](../../../college/1-1/basic-electrical-engineering/kb/data/source-manifest.json) lists the [CEA safety regulations, 2023](https://einspectorate.nagaland.gov.in/wp-content/uploads/2023/12/4.-Central-Electricity-Authority-Measures-relating-to-Safety-and-Electric-Supply-Regulations-2023.pdf). Requests to the CEA, its state-hosted PDF and BIS were blocked with HTTP 403. Current clauses, amendments and any BIS attribution could not be independently authenticated. No current Indian compliance claim or prescribed installation dimension follows from this review. Verify current official texts before any practical use.
- **Protective devices.** An equal outward and returning overload can give zero residual current. A small leakage imbalance can fall far below an ordinary overcurrent threshold. These two cases explain the different functions. The slide 9 glass cartridge carries no legible breaking-capacity evidence. The slide 24 photo does not establish a cleat installation. Slide 33’s “Paraphrase” is retained as written.
- **Earthing.** The textbook [pipe figure](../../../college/1-1/basic-electrical-engineering/assets/book/u5/theory/f4-29.png) and [plate figure](../../../college/1-1/basic-electrical-engineering/assets/book/u5/theory/f4-30.png) illustrate traditional arrangements. Fig. 4.30 labels the GI plate 60 cm × 60 cm × 6 mm. It does not confirm a 6.35 mm requirement. An inch is 25.4 mm, giving 3.175 and 6.35 mm for one eighth and one quarter inch. Slide 42 prints 3.18 cm, ten times the likely intended thickness. Slide 44 implies 4750 mm to the bottom, 1000 times the number in millimetres on slide 43. Slide 47 changes terminology. No inference about which method was intended is imposed.
- **Lead-acid.** [Fig. 4.31](../../../college/1-1/basic-electrical-engineering/assets/book/u5/theory/f4-31.png) places PbO₂ at positive and sponge lead at negative. Oxidation releases two electrons per Pb. The negative half-reaction has charge −2 on both sides and the positive half-reaction has zero on both sides. Cancelling two electrons leaves 2 Pb, 2 S, 8 + 2 = 10 O and 4 H on each side. Charging reverses the net reaction. The diagram on slide 56 explicitly shows Li⁺. It remains visible for source fidelity.
- **UPS.** [Fig. 5.44](../../../college/1-1/basic-electrical-engineering/assets/book/u5/theory/f5-44.png) places the battery on the DC link before the inverter. A static switch alone cannot generate AC. The original battery-to-switch path on slide 58 is therefore insufficient for the AC output shown. The three operating modes are differentiated on slides 60–62.

## Cross-resource decisions

- [Textbook Notes](../../../college/1-1/basic-electrical-engineering/unit-5.html) · [topics.json](../../../college/1-1/basic-electrical-engineering/kb/data/topics.json). Preserved Table 4.2 and qualified its limits. Clarified trip detection, the existing Fig. 4.26 current-division warning, neutral earthing, traditional electrodes, cell configurations, nominal voltage, cutoff, sulphation and UPS runtime. Repaired escaped reaction arrows and efficiency notation in the lead-acid section.
- [Short Notes](../../../college/1-1/basic-electrical-engineering/unit-5-short-notes.html) · corrected the assumed diversion of all current, distinguished example dimensions and battery values, and preserved the charging and discharging equations.
- [End-Sem Revision Notes](../../../college/1-1/basic-electrical-engineering/end-sem-notes.html) · preserved the source transcript and inserted linked editorial notes on pages 36, 39–41, 44–46, 49–50, 52–53, 55, 57, 60, 62, 65, 67–69, 71–72, 76, 78–82, 84–85, 87–88 and 92. These include the same reversed discharge diagram and lithium-ion mismatch. Page 71 also confuses limiting lightning damage with preventing strikes.
- [Textbook Questions](../../../college/1-1/basic-electrical-engineering/unit-5-questions.html) · trip settings are already qualified. External electron flow, discharge and charge equations and nominal voltage are correct. The charcoal and salt answer explicitly describes a traditional arrangement. No edits.
- [Solved papers](../../../college/1-1/basic-electrical-engineering/pyqs.html) · clarified fault return and disconnection in the 2023–24 and 2025–26 earthing answers, traditional upkeep in the 2024–25 pipe answer and example cell values in 2025–26. The reactions already balance.

## Slide checks

### 01 · Unit V · Mrs. S. Poornima

**Checked** · Title, department, class and author verified.

### 02 · Electrical installations and batteries · Outline

**Checked** · Outline compared with the R25 wording. See the coverage matrix.

### 03 · General layout of a power system

**Clarification · Scope of the diagram** — This is the generation-to-consumer network. The residential endpoint does not show the service entry, meter, main protection, distribution board or domestic final circuits.

Babu · KB topic index · pp. 200–201

### 04 · Low-voltage switchgear

**Clarification · Voltage class** — The slide uses the common AC equipment classification up to 1 kV. Equipment classification and statutory voltage categories serve different purposes. An isolator alone does not interrupt faults.

Babu · KB topic index · pp. 204–206

### 05 · Components of LT switchgear · Symbols

**Correction · Scope of the symbols** — The symbols describe functions across voltage classes. Oil and air-blast breakers and capacitive voltage transformers are typically associated with higher-voltage systems. A circuit symbol alone establishes no LV rating.

Babu · KB topic index · pp. 204–206

### 06 · Earth leakage circuit breaker (ELCB)

**Correction · Leakage and overcurrent** — A historical voltage-operated ELCB senses a rise in potential relative to a reference earth. An RCCB detects residual current, the imbalance of the currents through its sensing core. Neither 100 mA nor 100 ms is universal or a guarantee of personal protection. An RCCB needs separate overcurrent protection. An RCBO combines both functions.

KB · ELCB · HESCOM and DGT records

### 07 · Fuse types and element properties

**Clarification · Fuse element** — The designed element melts under sufficient current for sufficient time. The listed properties are design trade-offs. Silver and copper are good conductors with much higher melting points than tin or lead.

Babu · KB topic index · pp. 204–206

### 08 · Rewirable fuse

**Correction · Rewirable fuse** — A traditional kit-kat fuse is semi-enclosed. The carrier is reusable and the melted element is spent. The 200 A figure and replacement times are examples, not class limits.

Babu · KB topic index · pp. 204–206

### 09 · High rupturing capacity (HRC) fuse

**Clarification · Photograph identification** — The small photograph shows a transparent cartridge. It does not establish a high breaking capacity or show the filled ceramic construction described here. Confirm HRC classification from marked ratings and product data.

Babu · KB topic index · pp. 204–206

### 10 · Fuse operation

**Clarification · Current limitation** — A current-limiting fuse can clear a sufficiently large fault before the first prospective peak in its current-limiting range. Melting begins interruption. Clearing also requires arc extinction. Filler absorbs energy and helps form a high-resistance path. Slower overloads can last many cycles.

Babu · KB topic index · pp. 204–206

### 11 · Circuit breaker (CB)

**Clarification · Trip mechanisms** — The relay and trip-coil arrangement is one design. Breakers can also have integral thermal, magnetic or electronic releases. Tripping does not by itself make a faulty circuit safe to re-energise.

Babu · KB topic index · pp. 206–207

### 12 · Types of circuit breakers

**Correction · Device names** — A voltage-operated ELCB and a current-operated RCCB sense different quantities. The illustrated CT, relay and trip coil show an externally tripped breaker. The list mixes operating mechanisms, protective functions and interrupting media.

Babu · KB topic index · pp. 206–207

### 13 · Miniature Circuit Breaker (MCB)

**Correction · Limits of MCB protection** — An ordinary MCB protects against overload and short circuit. Its thermal element responds to heating caused by current. It is neither a general temperature sensor nor personal residual-current protection.

Babu · KB topic index · pp. 206–207

### 14 · Working Principle of MCB

**Correction · Two trip mechanisms** — A sustained overload heats and bends the bimetal, giving delayed operation. A sufficiently high fault current actuates the magnetic release rapidly. Actual trip time follows the device curve.

Babu · KB topic index · pp. 206–207

### 15 · Normal and Overload Conditions

**Clarification · Contact states** — The drawings show the latched and released positions. An open contact alone does not establish which release operated.

Babu · KB topic index · pp. 206–207

### 16 · Applications of MCB

**Clarification · Applications** — These are circuit examples. The appliance name alone cannot establish the required current rating, breaking capacity or additional protection.

Babu · KB topic index · pp. 206–207

### 17 · Molded case circuit breaker (MCCB)

**Correction · MCCB range** — The 63–200 A range here and 10–200 A on slide 20 are not universal limits. Product families span different frame and trip ratings. Resetting is distinct from clearing the cause of a fault.

Babu · KB topic index · pp. 206–207

### 18 · MCCB releases

**Clarification · Release designs** — A thermal-magnetic trip has a magnetic short-circuit element as well as the bimetal. A microprocessor trip is electronic. Temperature compensation, accuracy and environmental limits depend on design.

Babu · KB topic index · pp. 206–207

### 19 · Applications of MCCB

**Clarification · Trip settings** — Some MCCBs have fixed trips. Adjustable settings and motor-specific functions depend on the release fitted.

Babu · KB topic index · pp. 206–207

### 20 · MCB and MCCB comparison

**Correction · Read the ratings separately** — Both typical MCBs and MCCBs protect against overload and short circuit. Rated current in A describes continuous service under specified conditions. Breaking capacity is the prospective fault current interruptible at specified voltage and test conditions, often in kA. The table’s figures are not universal limits. MCB settings are usually fixed. MCCBs can be fixed or adjustable. Pole counts vary, including four-pole MCBs. Remote tripping or operation depends on accessories and model.

Babu · KB topic index · pp. 206–207

### 21 · Wiring

**Checked** · Section divider retained.

### 22 · Wire and cable

**Correction · Wire and cable terminology** — Wire can be bare or insulated. A cable may have one insulated core or several. A separate protective covering depends on construction. The slide provides no BIS document or clause for its narrow definitions.

Babu · KB topic index · pp. 201–204

### 23 · Five types of electrical wiring

**Checked** · All five methods listed, including the legacy lead-sheathed system.

### 24 · Cleat wiring

**Clarification · Photograph and historical context** — The photograph shows building wiring without a clearly identifiable traditional cleat arrangement. The text describes an older temporary method. The image cannot establish present suitability.

Babu · KB topic index · pp. 201–204

### 25 · Advantages of cleat wiring

**Clarification · Temporary use** — Ease of inspection or low cost does not make exposed wiring safe for a particular location.

Babu · KB topic index · pp. 201–204

### 26 · Disadvantages of cleat wiring

**Clarification · Voltage example** — The quoted 250/440 V is a historical example. A wiring method alone does not establish an allowable voltage or environment.

Babu · KB topic index · pp. 201–204

### 27 · Casing and capping wiring

**Clarification · Historical method** — The description concerns grooved wooden casing and capping. Contemporary enclosed trunking can have different materials and ratings.

Babu · KB topic index · pp. 201–204

### 28 · Casing and capping · Examples

**Checked** · Casing joints and grouped examples correspond to the preceding description.

### 29 · Advantages of casing and capping

**Correction · Residual hazards** — Covers reduce accidental contact. Damaged insulation, moisture, exposed joints and faults can still create shock or fire hazards. An enclosure’s actual environmental rating matters.

Babu · KB topic index · pp. 201–204

### 30 · Disadvantages of casing and capping

**Clarification · Materials** — The termite and combustibility remarks concern wood. Cost and availability vary with material and location.

Babu · KB topic index · pp. 201–204

### 31 · Batten wiring (CTS or TRS)

**Correction · Material and spacing claims** — Rubber sheathing is not universally chemical-, steam- or waterproof. The batten thickness and clip intervals are legacy examples, not installation specifications.

Babu · KB topic index · pp. 201–204

### 32 · Batten wiring · Photograph

**Checked** · Photograph explicitly identifies an older batten system.

### 33 · Advantages of batten wiring

**Clarification · Leakage risk** — Leakage depends on insulation condition, moisture and workmanship. Batten mounting by itself cannot guarantee a lower leakage current.

Babu · KB topic index · pp. 201–204

### 34 · Disadvantages of batten wiring

**Clarification · Voltage limit** — The 250 V statement cannot be generalised from the mounting method. Cable rating, support, environment and applicable rules govern suitability.

Babu · KB topic index · pp. 201–204

### 35 · Lead-sheathed wiring

**Clarification · Legacy system** — The lead-rich sheath and VIR insulation describe historical practice. The alloy percentage and bonding arrangement are examples. Treat lead as hazardous material.

Babu · KB topic index · pp. 201–204

### 36 · Surface and concealed conduit wiring

**Clarification · Reading the examples** — Surface and concealed refer to routing. Metallic and non-metallic describe material. These are separate classifications.

Babu · KB topic index · pp. 201–204

### 37 · Advantages of conduit wiring

**Correction · Conduit hazards** — Conduit reduces exposure but cannot eliminate shock, fire, abrasion or insulation damage. Conductive enclosures require appropriate protective measures. Environmental suitability depends on the complete system.

Babu · KB topic index · pp. 201–204

### 38 · Disadvantages of conduit wiring

**Clarification · Access and alterations** — Accessible routes with pull points and spare space may simplify changes. Concealed, crowded or damaged routes can make fault finding, repair and expansion difficult.

Babu · KB topic index · pp. 201–204

### 39 · Earthing and its necessity

**Correction · Protective and system earthing** — Protective earthing connects exposed conductive parts to the protective system. System earthing references a circuit point such as the neutral. Neither guarantees constant line voltage. Shock, fire and lightning risks require coordinated protection. IS refers to Indian Standards, and IEC is international.

Babu · KB topic index · pp. 208–210

### 40 · Electrical grounding · Photograph

**Clarification · Visible connection** — A photograph cannot establish protective continuity, fault-loop impedance or disconnection time.

Babu · KB topic index · pp. 208–210

### 41 · Plate earthing and videos

**Clarification · Unspecified thickness units** — The face is 600 × 600 mm. The likely conventional thicknesses are 3.18 mm for copper and 6.35 mm for GI, close to one eighth and one quarter inch. The indexed textbook example uses 6 mm GI. These are distinct examples. Neither the stated depth nor 5 Ω alone establishes safety. Salt and watering describe a traditional arrangement and may increase corrosion or upkeep.

Babu · KB topic index · pp. 208–210

### 42 · Plate earthing · Sectional drawing

**Correction · Dimension label** — The printed 60 × 60 × 3.18 cm implies 31.8 mm thickness. The likely intended example is 600 × 600 × 3.18 mm. The diagram is retained as printed. Do not use it as a construction specification.

Babu · KB topic index · pp. 208–210

### 43 · Pipe earthing

**Correction · Depth and fault current** — 4.75 mm cannot contain a 2 m vertical electrode. Slide 44 indicates approximately 4.75 m to the bottom. This is a drawing-specific inference. Pipe electrodes do not inherently carry more leakage current than plates. Soil, geometry, connections and loop impedance matter.

Babu · KB topic index · pp. 208–210

### 44 · Pipe earthing · Dimensions

**Clarification · Dimension check** — In this sketch $2.75\,\mathrm{m}+2\,\mathrm{m}=4.75\,\mathrm{m}$. This is total depth, distinct from the 2 m electrode length. The KB illustrates another pipe length, 2.5 m.

Babu · KB topic index · pp. 208–210

### 45 · Pipe earthing · Sectional drawing

**Clarification · Traditional illustration** — The drawing shows charcoal and salt. Moisture and soluble salts affect resistance and corrosion. Performance requires verification over time.

Babu · KB topic index · pp. 208–210

### 46 · Pipe earthing working

**Correction · Fault-current loop** — Current must return to its source through a complete loop, which may include protective conductors and soil. It divides among available paths. Touch and step voltages can remain dangerous. Loop impedance and protective-device operation must permit timely automatic disconnection. No single electrode resistance guarantees this.

Babu · KB topic index · pp. 208–210

### 47 · Earthing · Advantages and disadvantages

**Clarification · Ambiguous scope** — After pipe earthing, the wording switches to plates. It is unclear which advantages apply to which method. Leaching and corrosion depend on conditions. “Maintenance free” cannot eliminate inspection or testing.

Babu · KB topic index · pp. 208–210

### 48 · Batteries and classification

**Correction · Cells and energy** — A battery can contain one or more cells in series, parallel or a combination. Series voltages add. Parallel strings can increase available capacity. Terminal voltage varies with state of charge and load. Ions carry current in the electrolyte and electrons in the external metallic circuit.

Babu · KB topic index · p. 211

### 49 · Primary batteries

**Correction · Size and chemistry** — AA and AAA describe physical formats. Both primary and rechargeable versions exist. Chemistry and labelling determine rechargeability.

Babu · KB topic index · p. 211

### 50 · Primary battery examples

**Checked** · Product photographs preserved. Physical shape alone is insufficient to classify chemistry.

### 51 · Secondary batteries

**Correction · Net battery current** — A power supply may feed a load and charge the battery at the same time. At a common DC node, $I_{battery}=I_{source}-I_{load}$ with charging positive. The battery has one net current at an instant. The examples are not exhaustive.

Babu · KB topic index · p. 211

### 52 · Secondary battery examples

**Checked** · Two collections retained. The examples do not define all secondary chemistries.

### 53 · Primary and secondary cell comparison

**Clarification · Comparison limits** — Designed rechargeability is the defining distinction. Weight, useful life, cost per cycle, maintenance, efficiency and power depend on chemistry, size, duty and operating conditions.

Babu · KB topic index · p. 211

### 54 · Lead-acid battery · Electrodes

**Correction · Discharge diagram · reversed labels and current** — With a load, the negative lead (Pb) plate is the anode where oxidation occurs. The positive lead dioxide (PbO₂) plate is the cathode where reduction occurs. The electrolyte is dilute sulphuric acid (H₂SO₄). Conventional current flows through the load from positive to negative, opposite the marked i arrow. Electrons travel from negative to positive. Charging reverses the anode and cathode roles.

Babu · KB topic index · pp. 211–214

### 55 · Electrical characteristics of a lead-acid cell

**Correction · Voltage, capacity and sulphation** — Nominal voltage is about 2 V per cell. At rest, open-circuit voltage approximates EMF. On discharge $V\approx E-Ir$ in a simple model. The 2.2 V reading, 1.8 V cutoff and 90% Ah and 75% Wh efficiencies are examples. Capacity depends on discharge rate, temperature and cutoff. PbSO₄ forms normally on both plates. Persistent coarse sulphate after prolonged undercharge can reduce capacity.

Babu · KB topic index · pp. 211–214

### 56 · Charging and discharging

**Correction · Wrong chemistry and electron path** — The illustration shows lithium ions (Li⁺). It cannot describe a lead-acid cell. Electrons pass through the external circuit, never through the intact insulating separator. Ions move through the electrolyte and porous separator. The charger drives the reverse reaction.

Babu · KB topic index · pp. 211–214

### 57 · Uninterruptible power supply (UPS)

**Clarification · Backup duration** — UPS operation is limited by battery energy, load and conversion losses. Protection against disturbances varies by architecture.

Babu · KB topic index · p. 243

### 58 · UPS block diagram

**Correction · Battery path in this diagram** — The drawing appears to take the battery directly to the static switch. A switch cannot convert DC to AC. For the AC load shown, battery DC must feed an inverter before the load. In a double-conversion UPS the rectifier and battery support the DC link. A bypass, when provided, is a separate AC path.

Babu · KB topic index · p. 243

### 59 · UPS working principle

**Clarification · Block functions** — The rectifier supplies DC, the charger regulates battery charging and the battery stores chemical energy. The inverter produces AC. A transfer switch selects available AC paths. Their arrangement depends on the topology.

Babu · KB topic index · p. 243

### 60 · Offline (standby) UPS

**Clarification · Standby operation** — Normally mains feeds the load via the switch. On failure the battery and inverter take over. The stated 3–8 ms is an example. Suitability depends on load ride-through and output waveform.

Babu · KB topic index · p. 243

### 61 · Line-interactive UPS

**Clarification · Transfer interval** — Voltage regulation can correct moderate deviations without battery discharge. Loss of acceptable mains generally entails a short model-dependent transfer interval even with the converter connected.

Babu · KB topic index · p. 243

### 62 · Online (double-conversion) UPS

**Clarification · Zero transfer time** — In normal double conversion the inverter continuously supplies the load. The battery can sustain the DC link without an output transfer on mains failure. Bypass, economy mode and fault transitions may differ. Suitability requires checking load and continuity requirements.

Babu · KB topic index · p. 243

# English Civil-Engineering Terminology, Collocation, and Style

Use this file for English output. It covers terms that literal translation or generic AI prose gets wrong, collocations that sound natural to practising engineers, modality, units, and evidence language. For current editions of cited standards, see `standards.md`.

## 1. False friends and literal translations

| Avoid | Use | Note |
| --- | --- | --- |
| foundation pit | excavation, deep excavation, basement excavation, shaft | "Foundation pit" is a literal translation from Chinese; not idiomatic in English geotechnical writing |
| concrete template, building template | formwork; falsework for the supporting system | "Template" is a pattern or file; formwork is the mould for concrete |
| concrete pouring (formal reports) | concrete placing, concrete placement | "Pouring" is used on site and in trade press; formal reports and papers usually prefer placing |
| water-cement ratio with SCMs | water-binder ratio (w/b) | Use w/c only when cement is the only binder |
| bearing capacity of the pile foundation | single-pile axial compressive resistance; uplift resistance; lateral resistance | State the limit state and whether the value is characteristic or design resistance |
| settlement amount | settlement | "Amount" is redundant; add component or location if needed |
| rebar (in formal reports) | reinforcement, reinforcing steel, rebar (site usage) | "Rebar" is acceptable in inspection notes and method statements but less formal in papers |
| mud | bentonite slurry, support slurry, excavated material | "Mud" is colloquial; specify the fluid or material |
| geology condition | ground conditions, subsurface conditions | Standard collocation in investigation reports |
| geology report | geotechnical investigation report, ground investigation report | Use the report's actual title |
| construction level / site level | formation level, existing ground level, finished ground level | Specify the datum |
| load capacity | load-carrying capacity, resistance | For members, "load-carrying capacity" or "resistance"; for piles, use the limit-state term |
| strength grade of concrete C30 | concrete strength class C30, grade C30 concrete | Both appear; choose one convention and keep it |
| steel bar diameter | bar diameter, reinforcement diameter | Standard terms: longitudinal reinforcement, transverse reinforcement, stirrups, ties |
| soil layer number ③ | Layer ③, stratum ③ | Keep the borehole log notation consistent |
| dynamic penetration | standard penetration test (SPT), dynamic probing | SPT is 标准贯入试验; dynamic probing is a different test |
| static sounding | cone penetration test (CPT) | "Sounding" alone is ambiguous |
| low strain test | low-strain integrity test, sonic integrity testing (PIT) | Specify method and standard |
| ultrasonic detection | cross-hole sonic logging (CSL), sonic logging | For bored-pile access tubes: "cross-hole sonic logging" |
| water-stop curtain | cutoff wall, cutoff curtain | "Cutoff wall" is the usual English term; "cutoff curtain" is understandable but less common |
| dewatering curtain | cutoff wall / groundwater barrier | State whether it is temporary or permanent |
| mud jacking | grouting, void grouting, compensation grouting | Choose the specific technique |

## 2. Domain collocations

### Geotechnical and foundations

- ground investigation, borehole log, trial pit, in-situ test, laboratory test
- standard penetration test (SPT) blow count / N value; corrected SPT N value
- cone penetration test (CPT); cone tip resistance; sleeve friction
- groundwater level, standing water level, piezometric level, artesian pressure
- effective stress, pore-water pressure, consolidation, primary consolidation, secondary consolidation
- compression modulus, constrained modulus, elastic modulus, undrained shear strength
- shallow foundation, spread footing, strip footing, raft foundation, piled raft
- bored pile, driven pile, continuous flight auger (CFA) pile, diaphragm wall
- shaft resistance, base resistance, socket length, pile head, pile cap
- characteristic resistance, design resistance, ultimate limit state, serviceability limit state
- bearing capacity, allowable bearing pressure, settlement, differential settlement
- factor of safety, partial factor, resistance factor
- ground improvement, deep soil mixing, jet grouting, compaction grouting, compensation grouting
- excavation support, retaining wall, strut, anchor, tieback, waler, capping beam
- base heave, basal heave, piping, hydraulic heave, uplift, blow-in
- drawdown, recharge well, depressurisation, seepage, hydraulic gradient
- load test, static load test, integrity test, pile integrity testing, cross-hole sonic logging

### Concrete, materials, and structures

- concrete mix, mix proportion, binder content, water-binder ratio, slump, slump flow
- cementitious material, supplementary cementitious material (SCM), fly ash, ground granulated blast-furnace slag (GGBS), silica fume
- aggregate, coarse aggregate, fine aggregate, sand ratio, admixture, superplasticiser
- standard curing, same-condition curing, curing regime, formwork removal, striking
- compressive strength, cube strength, cylinder strength, characteristic strength, design strength
- elastic modulus, modulus of elasticity, stress, strain, curvature, crack width
- reinforcement cover, concrete cover, effective depth, reinforcement ratio, anchorage length, lap length
- limit state, ultimate limit state (ULS), serviceability limit state (SLS)
- load case, load combination, permanent action, variable action, characteristic value, design value
- bending moment, shear force, axial force, torsion, deflection, drift
- beam, column, slab, shear wall, coupling beam, transfer slab
- seismic precautionary intensity, seismic design intensity (Chinese practice); seismic grade of a frame or wall (Chinese practice); seismic design category (ASCE 7); ductility, overstrength
- structural steel, high-strength bolt assembly, friction surface, slip factor, weld quality class, weld defect
- fire protection, intumescent coating, corrosion protection, surface preparation

### Bridges, roads, tunnels, and water

- bridge span, simply supported span, continuous girder, box girder, T-beam, pier, abutment, pier cap
- bridge deck, deck overlay, waterproofing layer, expansion joint / expansion device, bearing, bearing seat
- elastomeric bearing, pot bearing, shear deformation, bearing displacement, deck joint gap
- condition state, condition rating, element-level inspection, visual inspection, chain drag, half-cell potential
- routine inspection, periodic inspection, special inspection, load rating
- pavement, asphalt mixture, binder content, asphalt content, air voids, porosity, Marshall stability, compaction degree
- subgrade, base course, cement-stabilised macadam, cement-stabilised base
- roadbed, settlement, rutting, cracking, stripping, compaction
- tunnel face, excavation face, benching, top heading, bench excavation, primary support, secondary lining
- crown settlement, crown displacement, peripheral convergence, clearance convergence
- rock bolt, forepoling, pipe roof, advance support, steel rib / steel arch, shotcrete, foot-locking anchor pipe
- reserved deformation allowance, overbreak, intrusion, cave-in, collapse, seepage, water inrush
- fault zone, weathered zone, rock mass classification, RMR, Q-system, BQ classification

### Project and software language

- method statement, construction sequence, hold point, witness point, inspection and test plan
- quality control, acceptance criterion, non-conformance, rectification, reinstatement
- monitoring frequency, warning threshold, trigger level, response action
- software module, user interface, data entry, data validation, audit log, export, notification, server side, client side
- not "advanced architecture", "powerful functions", "user-friendly interface" unless followed by a specific mechanism

## 3. Modality and obligation

| Term | Use | Do not use it for |
| --- | --- | --- |
| shall | mandatory requirement in specifications, contracts, and some codes | A suggestion, a customary practice, or a design preference |
| should | recommendation, expected good practice, or guidance | A mandatory requirement you want to soften |
| must | physical necessity, strong requirement, or an explicit external obligation | Routine specification language where "shall" is the convention |
| may | permission or genuine possibility | A definite result that the data establish |
| can | capability, possibility, or feasibility | Permission granted by a code or contract |
| will | future event or predicted outcome | A requirement ("the contractor will..." can be contractual only if the contract says so) |
| might / could | real uncertainty or speculation | A calculated result under stated assumptions |

Use one convention per document. If the target journal or code defines its modal verbs (for example, Eurocode conventions), follow it. Do not alternate between "shall" and "must" for the same obligation.

## 4. Tense and voice

- Past tense for what was done and observed: "Three boreholes were drilled to 30 m"; "The lining was cast in 9 m rings"; "Heave increased by 1.8 mm during the first lift."
- Present tense for what the document does, established behaviour, and code rules: "This paper compares two excavation sequences"; "Consolidation continues after pumping stops"; "EN 1997 adopts the partial factor method."
- Use active voice when the actor matters: "The contractor lowered the groundwater by 0.5 m before excavation" rather than "Groundwater was lowered".
- Use passive voice when the process or object is the topic and the actor is irrelevant: "Samples were cured for 28 d"; "The joint was cleaned and re-measured."
- Keep tense consistent within a paragraph. Do not switch from past to present mid-results because a sentence "sounds better".

## 5. Units, symbols, and numbers

- Space between value and unit: `12.5 m`, `69.4 MPa`, `28 d`, `0.84 mm/d`, `10 kPa`. Exceptions: `%` and angle symbols (`25%`, `12°C` or `12 °C`, following the target template).
- Use middle dot for multiplied units: `kN·m`, `kN·m/m`, `kg/m³`; do not write `kN.m` or `kN*m`.
- Range: en dash with spaces only if the target style requires; otherwise no spaces: `18–35 kPa`, `0.20–0.35 MPa`. A hyphen is for compound modifiers (`28-day strength`, `0.5 m thick`). Never use `~` for ranges in formal English.
- Use `×` for multiplication of dimensions: `42.6 m × 38.4 m`; in plain text, `x` is acceptable only when `×` is unavailable, and should be consistent.
- Keep significant figures consistent with the source and instrument precision. Do not turn 14 mm into 14.00 mm.
- Keep sign conventions explicit at first use: "settlement is positive downward", "sagging moments are positive", "compression is positive".
- Use SI symbols: `m`, `mm`, `kN`, `kPa`, `MPa`, `Pa`, `s`, `h`, `d` (day; avoid `D`), `°C`, `kg/m³`, `m/s`, `mm/d`. Use `tonne` as `t` if required by the template.
- Do not add plural "s" to unit symbols: `5 m` not `5 ms` for metres; `20 MPa` not `20 MPas`.
- Standard designations keep their form: `C30`, `HRB400`, `Q355B`, `I20`, `GB 50497-2019`, `ACI 318`, `AISC 360-22`, `ISO 2394:2015`. Verify editions per `standards.md`.

## 6. Evidence language

Use evidence labels when the reader needs to know the status of a claim:

- Code requirement: "GB 50497-2019 requires both a cumulative limit and a rate limit for excavation monitoring."
- Calculation: "The estimated additional settlement is 8.7 mm by the layer-wise summation method."
- Field measurement: "Inclinometer CX-05 shows 3.1 mm of additional movement between 10.0 m and 12.0 m depth this week."
- Engineering judgement: "The crack pattern is more consistent with restrained shrinkage than with flexural overload."
- To be verified: "No pump test was carried out in the sand layer; inflow is `[TBD: pump-test result]`."

Do not use a label as a substitute for the evidence or attach labels to every sentence.

## 7. Words and phrases to keep

Keep the flagged word when it is the precise term:

- "critical" in critical section, critical speed, critical state, critical hydraulic gradient, critical path
- "significant" in statistically significant (with test and p value) and significant figures
- "robust" in robust optimisation, robust control, robust statistics
- "ensure" when followed by a specific check or acceptance criterion
- "shall" in quoted specifications and contract clauses
- "seamless" only where the named product standard uses it (for example a seamless steel pipe), not as generic praise
- Technical names containing otherwise generic words: "Marshall stability", "compaction grouting", "consolidation settlement", "bearing capacity", "factor of safety", "serviceability limit state"

## 8. Quick replacements

| Avoid | Prefer |
| --- | --- |
| a large number of | many, or the actual number |
| in order to | to |
| due to the fact that | because |
| prior to | before |
| subsequent to | after |
| utilise | use |
| commence | start, begin |
| terminate | end, stop (unless contract termination) |
| in the event that | if |
| with respect to | for, about, on |
| a wide range of | the named types; or "several" |
| it can be seen that | delete and state the observation |
| there is a need to | must, or name the action |
| plays an important role in | affects, controls, contributes to (name the mechanism) |
| conduct an investigation of | investigate |
| perform an assessment of | assess |
| make a comparison between | compare |
| provide a description of | describe |

## 9. Pre-delivery checks

1. Is each technical term the one a practising engineer in that subfield would use?
2. Are the limit state, value type (characteristic/design/ultimate/measured), and unit stated?
3. Are modal verbs consistent with the obligation level?
4. Are abbreviations defined at first use and used consistently afterward?
5. Are units, ranges, dashes, and significant figures consistent with the target template?
6. Did any flagged phrase survive only because it is a genuine technical term?

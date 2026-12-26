# English Civil-Engineering Genre Playbooks

Use this file for English drafting and rewriting. It mirrors `genres-zh.md` with the registers and conventions of English-language practice. All project names, boreholes, measurements, and results in the examples are fictional illustrative data. Paired rewrites are in `examples-en.md`; terminology is in `terminology-en.md`; standard editions are in `standards.md`.

## 0. Shared principles

1. **Lead with the answer**: a Q&A answer gives the judgement first; a memo gives the recommendation; an abstract gives the method, result, and limit; a monitoring note gives the governing reading and the action.
2. **One job per paragraph**: judgement, condition, evidence, and action belong in separate paragraphs when each is substantial.
3. **Evidence travels with the claim**: object, location, time, method or test, and value type (measured, calculated, characteristic, design). If a needed value is missing, write `[TBD: ...]`.
4. **Actions are executable**: object + action + timing or frequency + limit or trigger. If those four cannot be written, the recommendation is still a slogan.
5. **Keep the boundary**: ground conditions, load case, construction stage, model assumption, test not performed. A recommendation without a limit is incomplete.
6. **Plain, not casual**: keep technical register; drop boilerplate, inflated verbs, and empty connectives.

## 1. Technical Q&A and engineering judgement

**Reader needs**: the answer, the mechanism, when it does not apply, and what to do on site.

**Shape**:

1. First sentence answers the question or names the controlling mechanism.
2. Second paragraph gives the mechanism chain or diagnostic criteria, with a number or a ratio where it helps.
3. Third paragraph gives controls or actions in priority order, with object and limit.
4. Last sentence gives the limit, the common misdiagnosis, or the missing information.

**Openers**:

- "The settlement is mostly consolidation of the soft clay, not seepage loss."
- "Whether this is A or B depends on the crack location and when it appeared."
- "Treat them differently."

**Avoid**: "plays a critical role", "is affected by various factors", "monitoring should be strengthened", "is of great engineering significance".

**Examples**: `en-01` (dewatering and settlement), `zh-04` (slab cracks).

## 2. Geotechnical investigation conclusions

**Reader needs**: whether the site is buildable, which stratum controls, what matters for excavation/piles/ground improvement, and what is missing.

**Shape**:

1. Site and strata: origin, sequence, thickness range, state parameters, groundwater type and standing level.
2. Controlling stratum and problems: excavation depth versus stratum, basal heave, overall stability, uplift, settlement; foundation bearing stratum.
3. Recommendations: support and cutoff, dewatering method, foundation type, monitoring.
4. Gaps: pump test not done, boreholes not terminated in competent stratum, no seismic testing.

**Patterns**:

- "Soft clay extends to about 12 m below existing ground level."
- "The stated resistance is a preliminary characteristic value for the dimensions and socket length given; it is not a design resistance."
- "No pump test was carried out in the sand layer, so inflow is [TBD: pump-test result]."

**Avoid**: "the site conditions are generally favourable", "effective measures should be taken". Tie each conclusion to a stratum or a limit state.

**Examples**: `en-02` (foundation memo, including the characteristically English memo header); `zh-02` (Chinese investigation conclusion).

## 3. Monitoring weekly or daily notes

**Reader needs**: what moved, where, how close to the trigger, and what to do next.

**Shape**:

1. Period and work status: dates, excavation or lining progress, key events.
2. Readings: maximum value, location, cumulative value, increment, rate, warning value, percentage of warning value; isolate points with a changed trend.
3. Surrounding environment and walkdown: building settlement, cracks, groundwater level, leakage.
4. Judgement: converging, stable, or accelerating; trigger reached?
5. Actions: added points, frequency, check surveys, support strengthening, response triggers with dates and values.

**Patterns**:

- "The maximum wall deflection is 26.8 mm at 9.5 m depth in borehole CX-07, against a cumulative warning value of 40 mm."
- "Movement at CX-05 between 10.0 m and 12.0 m depth increased by 3.1 mm this week at 0.84 mm/d, up from 0.41 mm/d last week."

**Conventions**: use one term for the trigger value throughout (warning value, alert value, or action level) and state the project definition; report cumulative and rate limits separately. Use `mm/d` for rate. State whether the reporting period is daily or weekly.

**Avoid**: "all indicators are within the safe range", "monitoring should be strengthened to ensure safety". Safety without a comparison to a limit is not a finding.

**Examples**: `zh-03` (excavation), `zh-06` (tunnel).

## 4. Design notes and calculation reports

**Reader needs**: governing standard and edition, model and assumptions, source of input parameters, results by load case, and limits of validity.

**Shape**:

1. Basis of design: standard title and edition, design working life, safety class, load class, seismic parameters; list only what is actually used.
2. Model and assumptions: model type, boundaries, material models, soil-structure interface, construction stages.
3. Inputs: source (test, back-analysis, code value), characteristic versus design values.
4. Results: load case, governing combination, calculated value, limit, utilisation; tabulate.
5. Conclusion and limits: which checks pass, what needs review if conditions change.

**Patterns**:

- "The model was calibrated against measured settlements, with typical section deviations of 8–15%."
- "Grouting pressure was not modelled, so the computed heave is about 18% below the measured 17.4 mm."
- "The result applies to medium-dense silty fine sand and DN800–DN1600 pipes; recalibrate for cohesive ground."

**Avoid**: "strictly complies with relevant codes", "all results meet the requirements" without listing cases and limits; "an advanced numerical method" without naming the model.

**Examples**: `en-02`, `en-04`.

## 5. Method statements and technical briefings

**Reader needs**: scope, sequence, control values, hold points, what to do when a limit is exceeded, and who decides.

**Shape**:

1. Scope and conditions: member or zone, dimensions, materials, environment, constraints.
2. Sequence and process parameters: lifts or panels, temperature, pressure, flow, spacing, time intervals.
3. Control values and checks: code or specification requirement plus project-specific value; method, frequency, responsible role.
4. Response to exceedance: trigger value, action, decision-maker, restart condition.
5. Records: temperature logs, witness records, acceptance records.

**Patterns**:

- "The method statement sets a maximum concrete placing temperature of 28 °C and a site slump of 160–200 mm."
- "When a sensor reading reaches the trigger value, cover the lift and stop cooling water; recording the value alone is not a response."
- "Foot-locking anchor pipes were increased from four to six per bay, each 4.5 m long."

**Modality**: "shall" for specification requirements; "should" for recommended practice; "may" for permitted options. Do not write every good practice as "must".

**Examples**: `zh-07` (mass concrete, Chinese format).

## 6. Inspection, condition assessment, and failure diagnosis

**Reader needs**: what was observed, the most likely cause, what it is not, what further testing is needed, and what to do by condition class.

**Shape**:

1. Object and measured facts: location, element, dimensions, material, quantified defect (width, length, offset, frequency).
2. Pattern: orientation, position, width, continuity, timing, relation to temperature, load, or construction sequence.
3. Differential diagnosis: evidence for and against each cause; separate capacity deficiency, restraint shrinkage, thermal effects, overload, construction defect, material problem.
4. Verification: tests needed, method, extent, acceptance basis.
5. Action by condition: observe, seal, strengthen, replace; state triggers.

**Patterns**:

- "The crack pattern is more consistent with restrained shrinkage than with flexural overload."
- "A cover of 12 mm is below the 15 mm specified and matters for durability, but it does not explain a 0.25 mm crack at midspan."
- "Seal the cracks if the check passes and widths are stable; if they continue to widen or pass through the slab, extend the investigation and carry out structural strengthening."

**Avoid**: "multiple factors contributed", "material, construction, and service conditions acted together" without evidence; "immediate strengthening is required" without separating stable from active defects.

**Examples**: `en-03` (bridge inspection), `zh-04`, `zh-05`.

## 7. Journal abstracts and paper paragraphs

**Reader needs**: the gap, what was done, how, the quantitative result, and where it applies.

**Abstract shape (single paragraph unless the journal specifies otherwise)**:

1. Context and gap: one or two sentences naming the missing quantitative basis.
2. Method: model, test, or field campaign; key parameters; calibration or validation.
3. Results: values with units and conditions; include the comparison or sensitivity that supports the claim.
4. Conclusion and limits: recommended value or criterion, applicable ground or member range, main limitation.

**Patterns**:

- "Existing practice selects a single grouting pressure by experience, with little quantitative guidance across pipe diameters and cover depths."
- "Raising the pressure from 0.20 MPa to 0.30 MPa reduced crown settlement from 18.6 mm to 9.4 mm; at 0.35 MPa the further reduction was 1.1 mm and grout breakout became more likely."
- "The proposed relief ratio applies to the 16 m deep excavation and 6.2 m tunnel on the soft clay site analysed here."

**Avoid**: "This paper proposes a novel method that significantly improves prediction accuracy and provides valuable insights for similar projects." State what was compared against what, with numbers and conditions.

**Cover letters, responses to reviewers, and conclusions** follow the same rule: claim plus evidence plus limit, no "sheds light", "paves the way", or "opens new avenues".

**Examples**: `en-04`; `zh-08` for the Chinese abstract convention.

## 8. Patent abstract and claims (style only, not legal advice)

**Reader needs**: field, technical problem, essential features and their connections, working process, and effect that follows from the structure.

**Shape**:

1. Name and field.
2. Components or steps and how they connect or follow one another.
3. Key parameters or algorithm and how they cooperate.
4. Scope of application and limits.

**Patterns**:

- "A distributed fibre-optic inclinometer for a retaining wall includes a sensing cable, a temperature compensation cable, an interrogator, and an edge computing unit."
- "The edge unit converts frequency shift to lateral displacement at set intervals and issues an alarm when the displacement rate exceeds a threshold."

**Avoid**: "simple structure, reliable performance, broad application prospects", "greatly improves monitoring accuracy", "provides a strong guarantee for engineering safety". State the effect as a consequence of a feature: "the cable can be tied to the reinforcement cage and installed with the wall, without occupying the excavation bench".

**Boundary**: do not alter claim scope, essential features, or required claim language; do not opine on infringement, patentability, or examination outcome.

**Example**: `zh-09`.

## 9. Software copyright and technical documentation

**Reader needs**: what the software does, runtime environment, module split, data flow, validation, and stated limits.

**Shape**:

1. Name, version, purpose, runtime environment, architecture (client-server, web, mobile).
2. Modules: data entry or acquisition, validation, calculation, query, reporting, warnings, administration.
3. Data flow: input, validation, storage, calculation, output, log.
4. Rules and exceptions: threshold source, duplicate records, expired calibration, prompts, manual confirmation.
5. Limits: does not replace site judgement; no universal preset thresholds.

**Patterns**:

- "On import, the software checks convergence format, point ID, and observation time."
- "Warning values are entered by the project lead; the software sets no default thresholds."
- "The software does not replace site walkdowns or engineering judgement."

**Avoid**: "rich functionality, stable performance, advanced architecture, all-round service". Replace adjectives with branches, fields, and operations.

**Example**: `zh-10`.

## 10. Technical and consulting reports

**Reader needs**: the problem, basis and assumptions, analysis, options compared on the same basis, the recommendation and its preconditions, and the risks.

**Shape**:

1. Summary: three to five points giving the recommendation and key conditions.
2. Basis and data: sources, completeness, gaps.
3. Analysis: model, cases, results; state the comparison basis.
4. Options: safety, cost, programme, constructability, operational impact, risk.
5. Recommendation and implementation: staged actions, monitoring or testing, triggers, responsibility.
6. Limitations and items to verify.

**Avoid**: "is of great practical significance", "provides a scientific basis for decision-making". Cite the section, table, or data source instead.

## 11. Engineering news and project briefings

**Reader needs**: what happened, when, what is technically notable, what it means, and what to watch.

**Shape**:

1. Lead: date, event, core facts and key figures.
2. Project composition and difficulty: structures, methods, interfaces; the source of the difficulty.
3. Significance: comparable, verifiable frame; avoid superlatives.
4. What to watch: operational risks, inspection cycles, unresolved issues.

**Patterns**:

- "The Shenzhen–Zhongshan Link opened to traffic on 30 June 2024. The link connects Shenzhen and Zhongshan over about 24 km and combines bridges, artificial islands, an immersed tunnel, and an underwater interchange; construction took about seven years."
- "From a delivery standpoint, the difficulty lies in the interfaces and transitions among the control works rather than in any single structure."
- "Whether operating data meet design expectations will only become clear after a full annual cycle, including the typhoon season."

**Avoid**: "a world-renowned mega-project", "demonstrates the wisdom and responsibility of engineers", "injects new momentum", "provides strong support". Prefer attributed facts, verifiable comparisons, and direct quotes.

**Example**: `zh-11` (Chinese news).

## 12. Common errors and fixes

| Problem | Symptom | Fix |
| --- | --- | --- |
| No stance | Only "should be emphasised" and "must be strengthened" | Give the judgement or controlling case in the first paragraph |
| Missing evidence | A number without location, case, or source | Add object, time, method; if unavailable write `[TBD: ...]` |
| Non-executable action | "Strengthen monitoring", "raise awareness" | Name the point, frequency, limit, and response |
| Missing condition | "The method is accurate" | State ground, parameter range, and validation error |
| Modal drift | "Should", "must", and "shall" for the same duty | Fix one convention and apply it |
| Wrong genre | News written as a paper; abstract written as a report | Rebuild to the matching section above |
| False friends | "foundation pit", "concrete template", "water-cement ratio" with fly ash | Use the standard terms in `terminology-en.md` |
| Overcorrection | Removing "critical", "shall", or "significant" where precise | Keep accurate terms; fix the sentence around them |

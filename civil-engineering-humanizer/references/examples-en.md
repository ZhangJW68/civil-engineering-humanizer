# English Paired Examples

These four cases are illustrative before/after pairs for English output. Project names, load-test values, bridge ratings, and numerical results are fictional and exist only to show register, structure, and modality. Standards and codes cited in the text are real; check the current edition before using them in project documents.

The `Before` texts deliberately reproduce generic English AI prose. They are not quotations from any model or author.

<!-- case: en-01 -->
## en-01 · Technical Q&A: excavation dewatering and settlement

**Prompt:** Why does groundwater control during deep excavation cause settlement of adjacent buildings, and how should it be managed?

**Before**

```text
In today's rapidly evolving landscape, deep excavations play a pivotal role in urban development. In recent years, groundwater control during deep excavation has attracted increasing attention. It is worth noting that settlement of adjacent buildings is caused by various factors, and effective measures should be taken to ensure structural safety. Specifically, dewatering lowers the groundwater table, which leads to consolidation of the soil. Moreover, the increase in effective stress causes settlement of the surrounding ground. Therefore, it is crucial to strictly comply with relevant codes and standards. In conclusion, a holistic approach is needed to mitigate the risks and ensure the safety of adjacent buildings.
```

**After**

```text
Groundwater control lowers the water table around an excavation, and the associated settlement comes from the resulting increase in effective stress. In a sand layer the response is almost immediate as pore water drains; in clay it is delayed because consolidation continues for months after pumping stops. The amount depends on how far the drawdown extends, the thickness and compressibility of the compressible layer, and the distance and foundation type of the building.

For a building on spread footings near the excavation, three controls matter. A cutoff wall that penetrates a low-permeability stratum limits the drawdown radius. If a full cutoff is not feasible, recharge wells between the excavation and the building can hold the water level near its original elevation. Pumping in stages and limiting the rate of drawdown reduces the peak hydraulic gradient and gives monitoring time to respond.

Monitor groundwater level, building settlement, and existing cracks before, during, and after pumping. Set both a cumulative settlement limit and a rate limit, as required for excavation monitoring under GB 50497-2019. A small settlement that continues at a steady rate is a different problem from a larger settlement that has stopped. Treat them differently.

If settlement is already occurring, reduce pumping first and check whether the groundwater level has recovered. Grouting or compensation grouting is a later option and should be based on measured soil and foundation data, not on crack width alone. The same mechanism applies to tunnels and diaphragm walls, so check the drawdown outside the excavation before adjusting the pump rate.
```

<!-- case: en-02 -->
## en-02 · Geotechnical design memo

**Prompt:** Write a short geotechnical memo with foundation recommendations for a building next to an existing structure (data illustrative).

**Before**

```text
With the rapid development of urban infrastructure, the geotechnical investigation of the site is of paramount importance. It is important to note that the subsurface conditions are complex and affected by multiple factors. The investigation was carried out in strict compliance with relevant standards. The site consists of fill, silty clay, and sand layers. The bearing capacity of the pile foundation is sufficient, and the settlement amount is within the allowable range. However, appropriate measures should be taken to ensure the safety of the adjacent structures. In conclusion, the investigation results provide valuable insights for the foundation design and lay the groundwork for construction.
```

**After**

```text
To: Design Team
From: Geotechnical Engineering
Subject: Foundation recommendations, Block B, Harbour Road site
Date: 2026-12-18

Subsurface conditions: Fill averages 1.8 m thick and is loose to medium dense. It is underlain by soft to firm silty clay (SPT N = 4–7) extending to about 12 m below ground, then dense sand to 21 m, and completely weathered granite below that. Groundwater was measured at 1.9 m depth in standpipes after 24 hours.

Recommendations: Use bored piles founded in the completely weathered granite. A 1.0 m diameter pile with a socket length of 3.0 m gives a preliminary characteristic axial compressive resistance of 4,200 kN. This assumes the characteristic parameters adopted for this site and a factor of safety of 2.5 on shaft and base resistance. Confirm the value by static load testing on two working piles to twice the characteristic resistance. Settlement of a single pile under working load is estimated at 8 mm, and pile group settlement at 15 mm. The adjacent Block A building sits on strip footings and will be sensitive to differential movement.

Risks: The soft clay layer will compress if the groundwater level drops during pile construction. Keep the casing above the measured water level or use a polymer stabiliser, and monitor Block A for settlement at 2-week intervals during piling.

We have not carried out a pump test in the dense sand, so the permeability value in the report is an estimate and should not be used for dewatering design. Please confirm the final pile layout before we issue the testing specification.
```

<!-- case: en-03 -->
## en-03 · Bridge inspection note

**Prompt:** Write a short biennial inspection note and list the required actions for a three-span composite bridge (data illustrative).

**Before**

```text
In recent years, with the rapid development of transportation infrastructure, bridge inspection has attracted increasing attention. It is important to note that the bridge inspected in this study is a vital lifeline structure that plays a pivotal role in regional connectivity. The inspection revealed several defects, which are the result of various factors. Specifically, cracks were found in the deck overlay, and the expansion joint was blocked. Moreover, bearings showed signs of aging. Therefore, effective measures should be taken to ensure structural safety. In conclusion, these findings provide valuable insights and shed light on the need for timely maintenance, paving the way for a holistic approach to bridge management.
```

**After**

```text
Bridge: Willow Creek Bridge, three spans of 30 m, composite steel girders on reinforced concrete piers. Inspection date: 2026-12-16. Weather: dry, 12 °C. Inspection type: biennial visual inspection with chain drag.

Deck and joints: Four transverse cracks, 0.2–0.6 mm wide, in the asphalt overlay over the eastbound span, two of them within 1.5 m of the expansion joint. The joint gap measures 28 mm against a design gap of 45 mm at 12 °C, and the trough is blocked with debris. The gap is too small for the current temperature; the deck is effectively restrained at that end.

Girders and bearings: No fatigue cracks were found at the bottom flange or stiffener welds. At Pier 2, four elastomeric bearings show shear deformation with 8 mm horizontal offset and surface cracking. Bearing seats are sound, and the pier cap has no vertical cracks.

Condition: Expansion joint condition state 3 (poor); bearings condition state 2 (fair) with local shear deformation at Pier 2; girders and piers condition state 1–2 (good to fair). There is no evidence of reduced load capacity. Joint blockage and bearing shear deformation change the end restraint and need repair before the summer temperature peak.

Actions: Clear the joint within 30 days and measure the gap again. Replace the four bearings at Pier 2 within 6 months. Re-inspect the joint monthly until it is cleared. If the measured gap remains below 35 mm after cleaning, check the abutment for movement before adjusting the joint.
```

<!-- case: en-04 -->
## en-04 · Journal abstract (English)

**Prompt:** Write an English journal abstract for a numerical study of an existing shield tunnel next to a deep excavation (data illustrative).

**Before**

```text
In today's rapidly evolving landscape, the interaction between deep excavation and existing tunnels has attracted increasing attention. It is worth noting that excavation unloading plays a crucial role in tunnel deformation, and various factors affect the response. This paper delves into the deformation mechanism of an existing shield tunnel subjected to adjacent excavation using a holistic approach. The results show that the proposed method can significantly improve prediction accuracy and provide valuable insights for engineering practice. In conclusion, this study paves the way for more reliable tunnel protection and demonstrates the transformative potential of advanced numerical methods.
```

**After**

```text
Adjacent excavation changes the stress state of an existing shield tunnel, but the relative contributions of unloading above the tunnel, heave of the excavation base, and lining stiffness are rarely separated. This paper examines those contributions using three-dimensional numerical models of a 6.2 m diameter tunnel 8.5 m from a 16 m deep excavation in soft clay. The hypoplastic model is calibrated against oedometer and triaxial tests, and the tunnel lining is represented by an equivalent shell with joints.

The calibrated model underestimates heave by 18%. Calculated vertical tunnel displacement is 14.3 mm against 17.4 mm measured at the end of excavation; the difference is attributed to grouting behind the lining, which the base model omits. Sensitivity analysis attributes about 55% of the computed heave to unloading above the tunnel, 30% to base heave, and 15% to lining stiffness. When the excavation is divided into three panels and excavated in two lifts, maximum tunnel heave falls from 17.4 mm to 11.8 mm in the calibrated model.

The results apply to soft clay with undrained shear strength of 18–35 kPa and may not hold for sand or for tunnels in close contact with a stiff stratum. A stress-relief ratio is proposed to estimate tunnel heave when excavation sequence data are available; it requires verification against field measurements from other sites.
```

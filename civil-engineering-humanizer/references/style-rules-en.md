# English Style Rules: From Generic AI Prose to Engineering English

This file explains the English patterns targeted by `style_rules.json` and `scripts/style_lint.py`. Rule IDs match the `en.*` entries in the JSON. Findings are editorial prompts, not grammatical verdicts. Preserve a flagged expression when it carries precise technical or contractual meaning.

## 1. Diagnostic order

Judge the draft at four levels before touching synonyms:

1. **Stance**: does the opening give the answer, judgement, or purpose?
2. **Condition**: does the claim state where it applies (soil, load case, exposure, construction stage, temperature, support condition)?
3. **Evidence**: calculation, test, field measurement, code requirement, engineering judgement, or item to be verified; do the values and units travel with the claim?
4. **Action**: who does what, to which object, when, and against which limit?

Most "AI phrasing" survives because these four are missing. Replacing "pivotal" with "important" does not fix an empty paragraph.

## 2. Openers and framing

| Pattern | Example | Why it fails | Rewrite move | Rule |
| --- | --- | --- | --- | --- |
| Era opener | "In today's rapidly evolving landscape..." | Adds a setting, not information | Start with the excavation, bridge, mix, or question | `en.template.era` |
| Growth clause | "With the rapid development of urban rail transit..." | Names a trend without a mechanism | Name the change and its engineering consequence | `en.template.rapid_development` |
| Attention cliché | "In recent years, X has attracted increasing attention." | Tells the reader what is popular, not what is unresolved | State the specific unresolved problem or project constraint | `en.template.recent_attention` |
| Signpost of importance | "It is important to note that..."; "It is worth noting that..." | Announces importance instead of showing it | Delete the frame and state the fact | `en.template.important_note`, `en.template.worth_noting` |
| Pivotal role | "plays a pivotal role in..." | Actor and mechanism are both vague | Say what the element does, under which condition, and how failure would show | `en.template.pivotal_role` |
| Realm or tapestry | "in the realm of...", "a rich tapestry of..." | Ornamental, not technical | Use the field or object name | `en.template.realm`, `en.inflated.tapestry` |
| Testament | "a testament to..." | Praise, not evidence | State what demonstrates what | `en.inflated.testament` |
| More than just | "more than just a retaining wall" | Elevating contrast without content | State the additional function and its mechanism | `en.template.more_than_just` |

Also remove: "It is no exaggeration to say", "In an era of", "Against the backdrop of", "At a time when". If a sentence survives deletion of the frame, the frame was not needed.

## 3. Inflated verbs, vague benefits, and marketing words

| Pattern | Why it fails | Rewrite move | Rule |
| --- | --- | --- | --- |
| delve into, navigate the complexities, shed light on, bridge the gap | Thesaurus verbs that hide the method or finding | Use investigate, test, compare, back-calculate, calibrate; state the finding | `en.inflated.delve`, `en.template.navigate_complexities`, `en.inflated.shed_light` |
| leverage, unlock the potential, empower | Management-speak; no mechanism | Use use, apply, combine, allow, enable; name the method and actor | `en.inflated.leverage`, `en.inflated.unlock`, `en.marketing.empower` |
| foster innovation/collaboration | Abstract benefit | Describe the practice or arrangement and its observed effect | `en.inflated.foster` |
| underscore the importance | Emphasis without content | State the consequence | `en.inflated.underscore` |
| valuable insights, pave the way, lay the groundwork | Contribution formulas | Name the result, dataset, criterion, or method | `en.inflated.valuable_insights`, `en.template.pave_way` |
| cutting-edge, state-of-the-art, paradigm shift, game-changer, revolutionary, transformative, world-class, unprecedented | Promotional register | Give the measured advantage, comparison basis, or actual novelty | `en.marketing.hype`, `en.marketing.hype_verbs`, `en.marketing.hyperbole` |
| holistic approach, multifaceted challenge, comprehensive framework | Claims breadth without listing parts | Name the components and how they interact | `en.template.holistic` |
| seamless | Usually marketing; sometimes means "no joint" | Say what connects to what, or write "continuous" where literal | `en.marketing.seamless` |
| of paramount importance, needless to say, it goes without saying | Inflation or filler | Delete and state the consequence | `en.vague.important_phrase` |

Keep these when they are technical terms: "critical section", "critical speed", "critical state", "significant figures", "significance level", "robust optimisation", "robust control", "seamless steel pipe" only if the product standard uses that name. Do not strip precision to avoid a linter hit.

## 4. Vague causes, measures, and compliance

| Pattern | Why it fails | Rewrite move | Rule |
| --- | --- | --- | --- |
| various factors, multiple factors, a combination of factors | The cause is not named | Name two or three controlling mechanisms and say how you would distinguish them | `en.vague.factors` |
| effective measures, appropriate measures, necessary measures | Measures are not named | Name the action, object, timing, and limit | `en.vague.measures` |
| strictly comply with relevant codes and standards | No code, clause, or check | Cite the code or clause (only if verified) and state the acceptance criterion or inspection step | `en.vague.comply` |
| ensure structural safety (with no check) | Assurance without a verification step | Say what is checked, against which limit, by whom | `en.vague.ensure` |
| relevant departments / relevant parties | Vague attribution | Name the responsible party or delete | `en.vague.relevant_parties` |
| significantly improved / dramatically reduced | Comparison without magnitude or test condition | Give the value, reference, and condition; otherwise state direction only | `en.inflated.unquantified` |

`ensure` and `guarantee` are strong words. Use them only where the following clause states the verification, inspection, or design control that makes them true. "Ensure the bearings are seated fully on the mortar pad and check contact with a 0.3 mm feeler gauge" is engineering; "ensure structural safety" alone is not.

## 5. Cohesion, transitions, and closers

- Use transitions for real logical relations, not rhythm. "However" should mark a contrast a reader would otherwise miss; "moreover" should add a genuinely separate point.
- Delete "It is worth noting", "It is important to note", "Notably", "Importantly" when the following sentence is the point itself.
- Avoid the mechanical ladder: "First... Second... Third... Finally...". Keep numbered steps only for construction sequence, test procedure, or calculation order, and then use actual step numbers rather than rhetorical signposts.
- "In conclusion", "To sum up", and "All in all" usually introduce a repetition. End on the strongest finding, limitation, or action instead. "In summary" is acceptable only where the genre requires an explicit summary box.
- Prefer concrete subjects to "There is/are" and "It can be seen that": "The tunnel heaved 14 mm" rather than "It can be seen that there is a heave of the tunnel".
- Avoid "not only... but also..." unless both clauses carry independent technical content; never use it just to add emphasis.
- "Not X but Y" is legitimate when correcting a real misconception. If the contrast is only rhetorical, state Y.

## 6. Sentence and paragraph shape

### 6.1 Length

Soft threshold: 32 words; hard prompt: 45 words. A sentence over 32 words usually carries two claims. Split by function: judgement, condition, evidence, consequence.

- Original: "A 1.0 m diameter pile with a socket length of 3.0 m gives a preliminary characteristic axial compressive resistance of 4,200 kN, based on the characteristic parameters adopted for this site and a factor of safety of 2.5 on shaft and base resistance."
- Revised: "A 1.0 m diameter pile with a socket length of 3.0 m gives a preliminary characteristic axial compressive resistance of 4,200 kN. This assumes the adopted characteristic parameters and a factor of safety of 2.5 on shaft and base resistance."

Long sentences are not forbidden. A clean conditional chain can run 35 words; mixed claims should not.

### 6.2 Rhythm and uniformity

With eight or more sentences, a sentence-length CV below 0.25 reads as generated or template-filled. Vary length by content: a short sentence for the judgement or limit, a longer sentence for the condition or mechanism. Avoid mechanical alternation.

### 6.3 Bullets and bold leads

- If more than 55% of blocks are bullets, the text is probably a list where it should be prose (`structure.bullet_dumping`). Checklists, inspection items, parameter schedules, and steps can be lists.
- If at least three bullets exist and half or more start with a bold lead-in (`**Label**: explanation`), the text has the AI summary pattern (`structure.bold_lead_bullets`). Convert to full sentences or a real table with parameters in columns.
- Do not use bold for emphasis inside body paragraphs; use it for labels only where the template calls for them.

### 6.4 Em dashes

Keep em dashes below about 5 per 1000 words (`punctuation.em_dash_overuse`). They are legitimate for a sharp aside, a range (en dash in ranges, not em dash), or an interruption. Most can be commas, colons, or full stops. Do not use spaced double hyphens (` -- `) as a substitute.

### 6.5 Paragraph length

A block over about 180 words usually mixes judgement, evidence, and limitations. Split by function. For long reports, a short lead paragraph with the recommendation followed by evidence paragraphs reads as expert writing.

### 6.6 Quantitative anchors

Text longer than about 60 words with no numeral, grade, code reference, or identifier triggers an information-level prompt (`content.no_quantitative_anchor`). Conceptual answers may legitimately have no values; technical conclusions should anchor at least one claim, using `[TBD: ...]` when data are missing. Never invent values to satisfy a linter.

## 7. Modality and tense

Choose the modal verb by function, not by politeness:

| Modal | Function | Misuse |
| --- | --- | --- |
| shall | requirement in specifications and contracts | Using "shall" for a suggestion; using "should" for a mandatory safety requirement |
| should | recommendation or expected practice | Turning a code requirement into "should" to avoid responsibility |
| may | permission or possibility | Using "may" when the evidence shows something is the case |
| can | capability or possibility | Using "can" for design permission granted by a code |
| must | strong necessity or physical requirement | Replacing "shall" in a contract clause |
| might / could | real uncertainty | Hedging a calculated value that is definite under stated assumptions |

Tense conventions in engineering and science writing:

- Methods and what was done: past tense ("Samples were cured for 28 d"; "The model was calibrated against...").
- What the paper or report does: present tense ("This paper compares...").
- Established behaviour and code requirements: present tense ("Shrinkage increases as the surface-to-volume ratio rises"; "The standard requires...").
- Results: past tense for what was observed ("Tunnel heave fell from 17.4 mm to 11.8 mm"); present tense for what the data show as a general pattern, used consistently.

Avoid agentless passive when the actor determines responsibility: "The contractor backfilled the trench in 1.0 m lifts" is better than "Backfilling was conducted" when the question is who did what. Passive is fine when the object or process is the topic.

## 8. English engineering register

- Prefer specific technical verbs: check, verify, back-calculate, calibrate, cure, grout, dewater, recharge, tie back, strut, vibrate, compact, core, load-test.
- Replace "do the monitoring of" with "monitor"; "carry out an investigation of" with "investigate"; "make an assessment of" with "assess".
- Quantify where possible: "settlement of 14 mm at the corner" not "settlement was observed".
- Do not stack noun chains beyond three or four modifiers. "Long-term settlement monitoring programme for the east approach" is easier to read than "east approach long-term settlement monitoring programme".
- Keep symbol and unit style consistent: `C30`, `HRB400`, `28 d`, `12.5 m`, `69.4 MPa`, `kN·m`, `25%`, `12 °C`, `2.5 × 10^5`. Use an en dash for ranges (`18–35 kPa`) and a hyphen only in compound modifiers (`28-day strength`, `0.5 m thick`). No space before `%` or `°C`; one space between number and unit (`12.5 m`).
- Define abbreviations at first use: "deep cement mixing (DCM) piles", "ground granulated blast-furnace slag (GGBS)".
- Keep sign conventions explicit: settlement positive/downward, heave positive/upward, sagging positive, compression positive. Do not switch silently.
- Use "test" as a noun, "test" or "tested" as a verb; "experiment" only when you mean an experiment, not a routine field or laboratory test.
- Avoid "utilise" when "use" is meant; avoid "commence" for "start"; avoid "prior to" for "before". These are not AI-specific, but they add officialese.

## 9. Terms and false friends

| Avoid | Use | Note |
| --- | --- | --- |
| foundation pit | excavation, deep excavation, basement excavation | Literal translation from 基坑 |
| concrete template / building template | formwork; falsework for the temporary support system | Template means a pattern in English |
| concrete pouring (formal reports) | concrete placing, concrete placement | "Pouring" is common on site but less formal in technical prose |
| water-cement ratio when SCMs are used | water-binder ratio (w/b) | Use w/c only when the binder is cement |
| bearing capacity of the pile foundation | single-pile axial compressive resistance, uplift resistance, or another named limit state | State characteristic or design value and the limit state |
| settlement amount | settlement | "Amount" is redundant; add location or component if needed |
| mud / slurry | bentonite slurry, support slurry, or the named fluid | "Mud" is colloquial in formal text |
| rebar (formal reports) | reinforcement, reinforcing steel | "Rebar" is acceptable in site instructions and notes |
| geology condition | ground conditions, subsurface conditions | Common collocation |
| construction site level | site level, existing ground level, formation level | Specify datum |

See `terminology-en.md` for collocations, modality pairs, and confusable terms.

## 10. Do not overcorrect

Keep the original wording in these cases:

- Quoted standards, contract clauses, and patent claims. Do not turn "shall" into "should" or rewrite "wherein" in a claim.
- Statistical significance with a reported test and p value; "significant" in "significant figures".
- Established technical names containing flagged words: "critical state", "critical hydraulic gradient", "robust control", "seamless steel pipe" if that is the product name.
- Legal or regulatory phrases such as "best practicable means" when quoting requirements.
- Necessary hedging: "may", "might", "appears", "is consistent with", "cannot be excluded" when the evidence is genuinely inconclusive.
- The user's required structure, headings, or headings language.

## 11. Before sending

1. Does the first paragraph answer the question or state the purpose?
2. Does every number, unit, code, and citation match the source or a visible `[TBD: ...]`?
3. Are modal verbs consistent with the obligation level?
4. Is there any era opener, "it is worth noting", "delve", "vital role", "various factors", "effective measures", or "in conclusion" left?
5. Are bullets genuinely list items, or is prose broken into pieces?
6. Does any sentence exceed 32 words without a single conditional chain?
7. Would a senior engineer ask "where is this number from" or "under what condition does that apply"? If so, revise.

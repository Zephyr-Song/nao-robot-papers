# Deep Reading Report 07 · MirrorBot (CHI '26)

> **中文速览**：带自适应镜面的移动机器人 vs 纯镜面 vs 混合 vs 对照的 4 条件实验；机器人微妙重定向目光促进陌生人眼神接触；三条设计含义（Knowing When to Withdraw / Facilitating Rather Than Performing / Ambiguity as a Design Resource）。RFA 的 withdraw/consent/alternatives 直接呼应。

---

# Deep Reading Report (English)

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | "When We're Looking at the Robot, We See Each Other": A Comparison of Robotic, Mirror-Based, and Hybrid Interventions for Stranger Interaction |
| Authors | Serena Ge Guo, Qi Yang, Jenny J Yu, Wenqian Niu, Yunting Yan (Cornell University), Guy Hoffman (Cornell University), Gilly Leshed (Cornell University), Keith Evan Green (Cornell University) |
| Venue | CHI '26 — Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems, Article 1291, pp. 1–34 |
| DOI | 10.1145/3772318.3791832 (verified via ACM DL, 2026-11-29) |
| Venue rank | CCF-A (HCI) |
| Related line | Builds on MirrorBot CHI EA '25 demo (10.1145/3706599.3721176) and a companion HRI '26 paper on robot-mediated mutual gaze (10.1145/3757279.3785647) |

## 2. Research Topic and Motivation

**The topic.** In public spaces, fleeting eye contact between strangers sparks connection — yet "civil inattention" (the social norm of politely not looking) plus phone absorption suppresses it. The paper asks whether a socio-spatial robot — **MirrorBot**, a mobile robot carrying adaptive mirrors — can *subtly redirect glances* so that strangers catch each other's eye and begin interacting.

**The motivation.** Third places (airports, lobbies, cafés) are socially rigid; technology so far mostly deepens disengagement. Prior stranger-interaction interventions (displays, prompts, ambient media) tend to be attention-grabbing — which violates the very norm (civil inattention) that makes eye contact feel safe and voluntary. The authors' insight is that the intervention must be **indirect and ambient**: rather than telling people to connect, it rearranges what people *see* so that connection becomes possible without anyone being put on the spot.

**Why mirrors.** A mirror is a culturally rich object: it shows you *yourself*, and — when angled — shows you *others looking in your direction*. MirrorBot exploits precisely this ambiguity: reflections shift between self-recognition and mutual recognition, so a glance at the robot can become a glance at a person without either party being overtly confronted.

**The gap the paper attacks.** Robotic mediation of stranger interaction existed (HRI work on robots joining groups, ice-breaker agents), but (a) no work compared *robotic vs. non-robotic (mirror-only) vs. hybrid* mediation head-to-head, and (b) the design principles for *withdrawal* and *consent* in such ambient interventions were not articulated.

## 3. Research Questions / Hypotheses

The paper's method section formalizes four hypotheses:

- **H1** — Initiating a conversation: the interventions increase conversation initiation vs. control.
- **H2** — Interpersonal closeness: participants feel closer to the stranger after interaction.
- **H3** — Togetherness: the intervention fosters a sense of shared experience.
- **H4** — Overall interaction experience: the mediated encounter is experienced positively.

…compared across four conditions: **robotic** (MirrorBot active), **mirror-based** (same mirrors, no robot agency), **hybrid** (robot + mirrors), and a control/waiting-room baseline.

## 4. Study Design and Method

**The system.** MirrorBot is a mobile robot with **actuated adaptive mirrors**. Its key states cycle between: showing the viewer *themselves*, showing the viewer *another person* (via reflection), and hybrid self/other compositions. Its "intervention" is entirely configurational — repositioning and re-angling reflective surfaces to engineer opportunities for mutual gaze. The paper documents the design and prototyping process, the state machine of mirror states, the dynamic interaction scenario, and the technical implementation — the transparency of this section is itself part of the paper's rigor.

**The experiment.** A four-condition comparison in a controlled waiting-room-like setting, with participants unaware of the intervention's purpose (cover story: waiting; Stage 2 deploys the manipulation; Stage 3 final survey and debrief).

**Measures — unusually well documented.** The paper's supplemental structure lists validated instruments per hypothesis: **Social Presence Scale; Relational Communication Scale (RCS); Human–Human Liking; Connection During Conversations; overall interaction experience; conversation-initiation measures; the Robotic Social Attributes Scale (RoSAS)** for the robot's social perception — plus behavioral measures (initiation counts, distances, timings) with a published **codebook**, and inferential statistics for every measure. Personality covariates are descriptively reported. This is a model of quantitative transparency for CHI system papers.

**Analysis.** Between-condition comparisons on survey composites and behavioral counts, integrated with semi-structured interview themes (the waiting-room experience, reactions to mirrors and gaze, robot's perceived role) — mixed-methods in the standard CHI pattern: numbers establish *that*, interviews establish *how it felt and why*.

## 5. How the Argument Is Made

**Argument 1 — Indirection works.** The core empirical claim: subtle, configurational redirection of gaze (no prompts, no notifications) measurably increases connection outcomes vs. control. The argument's force comes from the *condition ladder*: if mirror-only already moves outcomes, the *ambiguity* mechanism (seeing the other via reflection) carries weight; if robot+mirrors exceeds mirror-only, robotic agency (motion, timing) adds value on top. The paper can therefore decompose *what part of the intervention does the work* — a decomposition argument, the same logic RFA's A/B/C ladder uses.

**Argument 2 — The intervention must be deniable (consent by design).** Interview themes — playful interaction "requires framing, consent, and alternatives"; discomfort when interventions were too insistent — support the paper's design-implication triad: **Knowing When to Withdraw; Facilitating Rather Than Performing; Ambiguity as a Design Resource**. Evidentially, these are grounded in participants' own accounts of when the encounter felt safe vs. pressured — i.e., consent emerges as an *empirically demanded property* of ambient interventions, not a philosophical add-on.

**Argument 3 — Facilitation ≠ performance.** Cases where the robot's behavior drew attention to itself as spectacle (rather than disappearing into the arrangement) are documented as failures of the facilitating principle — the analysis holds the robot to the standard of *serving the human-human encounter*, with data.

## 6. Findings (condensed)

1. MirrorBot's glances-redirecting interventions foster conversation initiation, closeness, togetherness, and positive experience relative to baseline (H1–H4 pattern per condition in full text).
2. The mirror/ambiguity mechanism is a load-bearing part of the design: seeing the other *without being seen looking* lowers the social risk of a first glance.
3. Three design implications: **withdraw timing; facilitating over performing; ambiguity as a resource** — with consent and alternatives explicitly required for playful interventions.
4. Robot's social perception (RoSAS) shapes whether the intervention reads as caring or creepy.

## 7. Contributions

1. A head-to-head comparison of robotic vs. non-robotic vs. hybrid ambient mediation for stranger connection.
2. MirrorBot: a socio-spatial robot whose intervention mechanism is configurational rather than communicative.
3. Design principles (withdraw/consent/ambiguity) that generalize to any ambient social intervention.

## 8. Critique, Limitations, and Open Questions

- **One-shot encounters**: stranger ice-breaking is a single-episode interaction; nothing about *sustained* facilitation (weeks of group meetings) can be concluded.
- **Consent is pre-arranged, not live**: "framing and consent" here means the *setting's* framing and the participant's implicit consent to being in an ambient-intervention space. There is no in-interaction mechanism by which a person *withdraws* — withdrawal is the robot's designers' choice, not the person's right.
- **Dyadic target**: the intervention creates *pairwise* glances; multi-party attention allocation (who in a group gets looked at) is out of scope.
- **Open question for RFA**: this paper says the *intervention* should know when to withdraw; RFA asks whether *the intervened-upon* should hold that power instead.

## 9. Relevance to the RFA Project (detailed mapping)

| RFA element | Grounded in this paper |
|---|---|
| Design Implications section's backbone | The withdraw / facilitate-not-perform / ambiguity triad, cited nearly verbatim as CHI '26 design guidance |
| RFA's post-refusal behavior (silent head-down, no attribution) | "Knowing when to withdraw" — withdrawal without converting itself into a new, attention-grabbing event |
| Ambiguity of the robot's pause (group cannot tell who refused) | "Ambiguity as a design resource" — the same ambiguity mechanism, redirected from enabling eye contact to protecting refusers |
| Consent requirement | RFA operationalizes consent *live* (grant/revoke) where MirrorBot has it *ambient* (framing) — citable as "consent demanded by participants, unimplemented as a right" |
| Alternatives requirement (robot must still function for the group) | RFA's rule that non-directed actions (general summaries) survive individual refusal — refusal blocks attention, not the robot |
| Experiment decomposition logic (which part of the intervention works) | Methodological template for RFA's A/B/C ladder |

## 10. Differentiation and Citation Strategy

- **Cite in Related Work (social robots mediating human connection)** and heavily in **Design Implications** — this is RFA's closest CHI '26 neighbor and freshest CCF-A endorsement of its values.
- **Differentiation sentence**: *"MirrorBot embodies the insight that ambient interventions must know when to withdraw; we give the withdrawal decision to the people the intervention acts upon — converting a designer's judgment into a member's right."*
- **Cite in System Design** for the ambiguity principle protecting refusers' anonymity.
- **Honest boundary**: do not cite as evidence about groups or sustained facilitation; its setting is dyadic strangers, one episode.

## Source Note

Compiled 2026-11-29 from the ACM DL verified abstract, the paper's published table-of-contents/section structure (hypotheses, measures, codebook, design-implication titles), the keyword-index record, and the companion MirrorBot-line papers. Statistical results per hypothesis must be read from the full text before quoting numbers.

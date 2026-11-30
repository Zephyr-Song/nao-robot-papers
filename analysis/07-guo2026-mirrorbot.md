# Deep Reading Report 07 · MirrorBot (CHI '26)

> **中文速览**：MirrorBot 用带自适应镜面的移动机器人redirect 陌生人的目光，做 2×2 四条件（robot / mirror / hybrid / control）实验，90 人配成 45 对；启动对话率从 39% 升到 83%，但共享注意仅 23%、情绪披露仅 8.8%。论文提出「知道何时撤退 / 促进而非表演 / 把模糊性当资源」三条设计含义。RFA 的 withdraw、consent、alternatives 三条主线直接呼应，且这篇把「同意是被参与者要求的属性、却未被实现为权利」说得最清楚。

---

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | "When We're Looking at the Robot, We See Each Other": A Comparison of Robotic, Mirror-Based, and Hybrid Interventions for Stranger Interaction |
| Authors | Serena Ge Guo, Qi Yang, Jenny J Yu, Wenqian Niu, Yunting Yan, Guy Hoffman, Gilly Leshed, Keith Evan Green (Cornell University) |
| Venue | CHI '26 — Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems, Article 1291, pp. 1–34 |
| DOI | 10.1145/3772318.3791832 |
| Venue rank | CCF-A (HCI); CHI is the flagship general HCI conference |
| Related line | Builds on the MirrorBot CHI EA '25 demo (10.1145/3706599.3721176) and a companion HRI '26 paper on robot-mediated mutual gaze (10.1145/3757279.3785647) |
| Study scale | 2 × 2 factorial / four conditions; 90 participants organized into 45 dyads; between-condition survey, behavioral, and interview measures |

## 2. Research Topic and Motivation

**The topic.** In public spaces, a fleeting exchange of glances between strangers is often the first step toward connection — but "civil inattention," the norm of politely not looking, combined with phone absorption, suppresses it. The paper asks whether a **socio-spatial robot** carrying adaptive mirrors can *subtly redirect glances* so that strangers catch each other's eye and begin talking, without ever telling them to do so.

**Why it matters.** Third places — airport lounges, lobbies, cafés — are socially rigid, and most technology introduced into them has deepened disengagement rather than relieved it. Prior interventions (displays, prompts, ambient media) are typically attention-grabbing, which violates the very norm that makes a first glance feel safe and voluntary. The paper's central insight is that an intervention into civil inattention must itself be **indirect and ambient**: rather than instructing people to connect, it rearranges what people *see* so that connection becomes possible without anyone being put on the spot.

**Why mirrors.** A mirror is a culturally rich and psychologically ambiguous object: it shows you yourself, and — when angled — shows you others who are looking in your direction. MirrorBot exploits exactly this ambiguity. Reflection shifts between self-recognition and mutual recognition, so a glance at the robot can become a glance at a person without either party being overtly confronted. The mechanism is configurational rather than communicative: the robot engineers *opportunities* for mutual gaze; it does not issue invitations.

**The gap attacked.** Robotic mediation of stranger interaction was not new — HRI work had studied robots joining groups and ice-breaker agents — but two things were missing. First, no study had compared **robotic versus non-robotic (mirror-only) versus hybrid** mediation head-to-head, so the field could not say which part of such an intervention does the work. Second, the design principles governing **withdrawal and consent** in ambient interventions had not been articulated. The paper's contribution is strongest where these two gaps meet: it uses the condition ladder to decompose the mechanism and uses participants' accounts to derive consent-centered design principles.

**Why the dyadic, one-shot setting matters.** The study targets pairs of strangers in a waiting-room-like setting, each encountering the intervention once. This is deliberately the *minimal* social unit and the *minimal* temporal exposure — a choice that makes the findings clean and bounded. It also means the paper cannot speak to sustained facilitation, group-level attention allocation, or long-term relationships; those absences define the honest citation boundary for RFA.

## 3. Research Questions / Hypotheses

The paper formalizes four hypotheses:

1. **H1 — Conversation initiation.** The interventions increase conversation initiation relative to the control condition. This is the primary behavioral claim and the one the paper reports most dramatically.

2. **H2 — Interpersonal closeness.** Participants feel closer to the stranger after the mediated interaction, tested with validated relational scales.

3. **H3 — Togetherness.** The intervention fosters a sense of shared experience — a distinct construct from liking, since two people can enjoy an encounter without feeling it was *theirs*.

4. **H4 — Overall interaction experience.** The mediated encounter is experienced positively overall.

These are compared across four conditions: **robotic** (MirrorBot acting), **mirror-based** (the same mirrors without robot agency), **hybrid** (robot and mirrors together), and a **control** waiting-room baseline. The 2 × 2 arrangement is what permits the decomposition argument: if mirror-only already moves outcomes, the ambiguity mechanism carries weight; if the robot-plus-mirror condition exceeds mirror-only, robotic agency adds value on top.

## 4. Study Design and Method

**The system.** MirrorBot is a mobile robot with actuated adaptive mirrors. Its states cycle among showing the viewer themselves, showing the viewer another person via reflection, and hybrid self/other compositions. The intervention is entirely configurational — repositioning and re-angling reflective surfaces to engineer opportunities for mutual gaze. The paper documents the design and prototyping process, the state machine of mirror states, the dynamic interaction scenario, and the technical implementation. This transparency is part of the paper's rigor: a reader can see exactly which mirror configurations correspond to which claimed effects.

**The experiment.** A four-condition comparison in a controlled waiting-room-like setting. Participants were unaware of the intervention's purpose, under a cover story of simply waiting. The procedure ran in stages: an initial waiting period, deployment of the manipulation, and a final survey plus debrief. The use of a cover story is methodologically important — it preserves the spontaneity that civil inattention depends on; telling participants "this is a study about meeting strangers" would have destroyed the very norm being studied.

**Participants and dyads.** Ninety participants were organized into **45 pairs**, each pair constituting a stranger dyad. Working at the dyad level is appropriate because the outcome variables — mutual gaze, conversation initiation, closeness — are inherently relational; measuring individuals alone would miss the phenomenon. The sample size supports inferential comparison across the four conditions.

**Measures.** The paper's measurement structure is unusually well documented for an HCI system study. Validated instruments include the **Social Presence Scale**, the **Relational Communication Scale (RCS)**, **Human–Human Liking**, **Connection During Conversations**, and an overall interaction-experience measure. Conversation initiation is measured behaviorally. The **Robotic Social Attributes Scale (RoSAS)** captures how the robot itself is socially perceived — important because the same configurational move can read as caring or creepy depending on attributed warmth and anthropomorphism. Personality covariates are reported descriptively. Behavioral measures include initiation counts, distances, and timings, accompanied by a published **codebook** — a transparency practice that lets readers audit the behavioral coding.

**Analysis.** Between-condition comparisons on survey composites and behavioral counts, integrated with semi-structured interview themes covering the waiting-room experience, reactions to mirrors and gaze, and the robot's perceived role. This is the standard CHI mixed-methods pattern: numbers establish *that* an effect occurred; interviews establish *how it felt and why*. The inferential statistics are reported for every measure, and the codebook supports replication of the behavioral analysis.

**Key behavioral results.** Conversation initiation rose to **83%** in the strongest intervention condition against **39%** in the control — a large effect that carries H1. More telling for RFA's purposes, however, are the deeper measures: **shared attention was 23%** and **emotional disclosure was 8.8%**. These figures matter because they show the intervention's reach is real but bounded: it reliably gets strangers to start talking, but it only modestly produces mutual attention and rarely produces personal disclosure. A careful reading treats 83% as evidence that ambient redirection works and 23%/8.8% as evidence that it works *shallowly* — which is exactly what a design that relies on ambiguity should be expected to do.

## 5. How the Argument Is Made

**Argument 1 — Indirection works.** The core claim is that subtle, configurational redirection of gaze — no prompts, no notifications — measurably increases connection outcomes relative to control. Its force comes from the **condition ladder**: the four conditions form a decomposition, not merely a list. If mirror-only already moves outcomes, the ambiguity mechanism is load-bearing; if the hybrid condition exceeds mirror-only, robotic agency contributes independently. This is an argument that isolates *what part of the intervention does the work*, and it is the same logic RFA's ungated / static-grant / dynamic-refusal ladder uses.

**Argument 2 — The intervention must be deniable.** Interview themes show that playful interaction "requires framing, consent, and alternatives," and that discomfort arose when interventions became too insistent. From this the paper derives its design-implication triad: **Knowing When to Withdraw**, **Facilitating Rather Than Performing**, and **Ambiguity as a Design Resource**. Evidentially these are not philosophical add-ons; they are *empirically demanded* properties. Participants' own accounts of when the encounter felt safe versus pressured are the data, and the design implications are the authors' response to that data.

**Argument 3 — Facilitation is not performance.** Cases where the robot's behavior drew attention to itself as spectacle, rather than disappearing into the arrangement, are documented as failures of the facilitating principle. The analysis holds the robot to the standard of *serving the human–human encounter*, and it does so with observational evidence — a move that gives the design principle genuine critical bite rather than decorative status.

**What the argument depends on.** It depends on the cover story having preserved natural behavior, on the condition ladder having isolated mechanisms cleanly, and on the interview data genuinely reflecting participants' experiences rather than post-hoc rationalizations. It also depends on treating "consent" as an emergent experiential requirement — which is precisely why the paper can say consent is *demanded* without claiming it was *implemented as a right*.

## 6. Findings

1. **Conversation initiation nearly doubles.** Initiation reached 83% in the strongest intervention condition versus 39% in control. This is the headline result and the clearest support for H1: an ambient, non-directive rearrangement of the visual field can get strangers to start talking.

2. **The effect is real but shallow.** Shared attention was 23% and emotional disclosure 8.8%. These figures qualify the headline: the intervention opens a door but does not walk through it. For RFA, this is a useful corrective against over-claiming what ambient or indirect social interventions accomplish — they lower the cost of a first move, they do not guarantee reciprocity.

3. **The ambiguity mechanism matters.** Seeing the other person *without being seen looking* lowers the social risk of a first glance. The mirror-only condition's performance relative to control supports this; the hybrid condition's performance relative to mirror-only speaks to what robotic motion and timing add. The paper thereby distinguishes "the mirror does the work" from "the robot adds value."

4. **Three design implications.** Knowing When to Withdraw: the intervention should stop at the right moment rather than persist into awkwardness. Facilitating Rather Than Performing: the robot should disappear into the arrangement rather than become the event. Ambiguity as a Design Resource: deniability is what makes the encounter safe. Explicitly, participants required *framing, consent, and alternatives* for playful interventions.

5. **Robot social perception conditions acceptance.** RoSAS results indicate that the robot's perceived social attributes shape whether the intervention reads as caring or creepy — a reminder that the same mechanical behavior can land differently depending on the agent's attributed character.

## 7. Contributions

The paper makes three contributions. First, a **head-to-head comparison** of robotic, non-robotic mirror-based, and hybrid ambient mediation for stranger connection — a decomposition the field lacked. Second, **MirrorBot** itself: a socio-spatial robot whose intervention mechanism is configurational rather than communicative, expanding the design repertoire for social robots beyond speech and gesture. Third, and most durable, a set of **design principles — withdrawal timing, facilitating over performing, and ambiguity as a resource — that generalize to ambient social interventions well beyond this one system**. For RFA, the third contribution is the most citable, because it speaks directly to how a robot should behave after a refusal and how anonymity can be preserved through ambiguity.

## 8. Critique, Limitations, and Open Questions

- **One-shot encounters only.** Stranger ice-breaking here is a single episode. Nothing can be concluded about *sustained* facilitation across weeks of repeated group meetings, which is RFA's scenario.

- **Consent is pre-arranged, not live.** "Framing and consent" in this study means the setting's framing and the participant's implicit consent to being in an ambient-intervention space. There is **no in-interaction mechanism by which a person withdraws** — withdrawal is the designers' choice, not the person's right. This is the exact gap RFA operationalizes.

- **Dyadic target.** The intervention creates pairwise glances. Multi-party attention allocation — who in a group gets looked at, who is repeatedly exposed — is out of scope, and so are the power dynamics of being singled out in front of others.

- **Shallow reciprocity.** With shared attention at 23% and emotional disclosure at 8.8%, the paper's strongest effect is on initiation, not on connection depth. A reader should not cite MirrorBot as evidence that ambient mediation builds relationships.

- **Consent of the observed.** The mirrors sense and reflect others in a shared space; the paper's design-implication discussion demands consent, but the mechanics of bystander consent in a public setting remain unresolved.

- **Open question for RFA.** MirrorBot says the *intervention* should know when to withdraw. RFA asks whether the *intervened-upon* should hold that power instead. The paper identifies the requirement; RFA relocates the authority.

## 9. Relevance to the RFA Project

| RFA element | Grounded in this paper |
|---|---|
| Design Implications backbone | The withdraw / facilitate-not-perform / ambiguity triad, citable as CHI '26 design guidance |
| RFA's post-refusal behavior (silent head-down, no attribution) | "Knowing when to withdraw" — withdrawal must not convert itself into a new attention-grabbing event |
| Ambiguity of the robot's pause (group cannot tell who refused) | "Ambiguity as a design resource" — the same mechanism, redirected from enabling eye contact to protecting refusers |
| Consent requirement | RFA operationalizes consent *live* (grant/revoke) where MirrorBot has it *ambient* (framing) — citable as "consent demanded by participants, unimplemented as a right" |
| Alternatives requirement | The robot must still function for the group; RFA's rule that non-directed actions (general summaries) survive individual refusal mirrors "facilitating rather than performing" |
| Experiment decomposition logic | The 2 × 2 condition ladder is the methodological template for RFA's ungated / static-grant / dynamic-refusal A/B/C design |
| Depth-vs-initiation distinction | 83% initiation versus 23%/8.8% shared attention/disclosure cautions RFA to measure exposure and coordination separately from surface compliance |

This is RFA's **closest CHI '26 neighbor and its freshest CCF-A endorsement of its values**. The withdraw / facilitate / ambiguity triad can be cited nearly verbatim as design guidance, and the paper's status as a full CHI paper — not a workshop or demo — makes that guidance hard for a reviewer to dismiss. The citation's rhetorical strength is that it comes from a paper whose authors arrived at consent-centered principles empirically, from participants' discomfort, rather than from a position paper.

The most important conceptual mapping is the **relocation of withdrawal authority**. MirrorBot treats "knowing when to withdraw" as a designer's responsibility: the system must detect the right moment and stop. RFA treats it as a member's right: the person refuses, anonymously, and the robot stops. Both aim at the same experiential outcome — an intervention that does not overstay — but they locate control differently. Stating this contrast explicitly lets RFA claim a genuine advance rather than a restatement.

A second mapping concerns **ambiguity**. In MirrorBot, ambiguity protects the person who glances by making the glance deniable. In RFA, ambiguity protects the person who refuses by making the refusal unattributable. The structural identity is exact: in both cases, the system deliberately withholds information that would let others assign an action to an individual. This is the cleanest theoretical link between the two papers and the one RFA should foreground in its Design Implications section.

## 10. Differentiation and Citation Strategy

**Where to cite.** Related Work (social robots mediating human connection); System Design (ambiguity protecting refusers' anonymity); Design Implications (withdraw / facilitate / alternatives); cautiously in Discussion as a depth-of-effect contrast.

**Differentiation sentence.** *"MirrorBot embodies the insight that ambient interventions must know when to withdraw; we give the withdrawal decision to the people the intervention acts upon — converting a designer's judgment into a member's right."*

**Honest boundary.** Do not cite MirrorBot as evidence about groups or sustained facilitation; its setting is dyadic strangers in a single episode. Do not cite it as implementing consent — it *demands* consent as a design requirement but implements no live refusal mechanism. Do not cite the 83% figure as evidence about anything beyond conversation initiation in that setting. And do not present the 23%/8.8% figures as RFA's outcomes; they are a caution about effect depth in a different phenomenon.

## 11. What a Careful Reader Should Take Away

The lasting lesson is that **the most effective social intervention may be the one that disappears**. MirrorBot does not speak, prompt, or notify; it rearranges the visual field so that a person can make the first move without being caught making it. The 83% initiation result is evidence that removing the social cost of a first glance is enough to change behavior. For RFA, the corresponding insight is that a refusal interface should not announce itself — the robot's withdrawal should be quiet enough that the group does not reorganize around the refusal.

A second lesson is that **consent can be empirically demanded before it is technically implemented**. Participants in MirrorBot articulated the need for framing, consent, and alternatives when interventions became insistent. That is a finding about user values, not a claim about a system feature. RFA can cite it honestly as motivation while being explicit that the *implementation* of live, anonymous refusal is its own contribution.

A third lesson is a warning about **effect depth**. A large behavioral effect (39% → 83% initiation) coexisted with modest shared attention (23%) and rare emotional disclosure (8.8%). HCI interventions often move the easy, visible behavior while leaving the deeper relational outcome largely untouched. RFA's evaluation should therefore resist treating "the robot stopped" as the only outcome; it should also measure whether members *felt* freer and whether coordination genuinely survived.

Finally, the paper marks a conceptual fork that RFA sits squarely on: an ambient intervention can either be designed to withdraw on its own schedule, or be designed so that the people it acts upon control the withdrawal. MirrorBot takes the first path and, in its design implications, points toward the second. RFA is the second path made concrete — with an authority model, a state machine, and an experiment to test whether giving people that control costs the group anything.

## 12. Source Note

Compiled from the ACM DL verified publication record for CHI '26 (DOI 10.1145/3772318.3791832), the paper's published section and table-of-contents structure (four hypotheses, four conditions, validated measure list, behavioral codebook, and design-implication titles), the companion MirrorBot-line papers, and team-verified headline figures (2 × 2 / four conditions; 90 participants / 45 pairs; 83% initiation vs 39%; shared attention 23%; emotional disclosure 8.8%). These verified figures may be quoted. Exact per-hypothesis statistics, the complete list of survey measures, interview excerpts, and the wording of the three design-implication sections should be confirmed against the full text before any direct quotation beyond the verified numbers above.

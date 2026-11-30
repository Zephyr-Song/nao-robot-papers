# Deep Reading Report 06 · ChatMuse (UIST '26)

> **中文速览**：ChatMuse 用 MR 头显为三人/四人小组中的「唯一佩戴者」提供主动式实时对话建议，分析全员言语与非言语线索并把建议浮层放在交谈对象头顶。研究采用 within-subject 三条件（基线 / 无反馈增强 / 完整 ChatMuse）+ Latin square（N=18，6 组，3 主题，每场 15 分钟），萃取出 7 项收益并基于 209/271 条 AI 推理阐释做对照。它证明「主动 agent + 群体对话」是 UIST 认可赛道，但也把「谁受益、谁被分析、谁被公开点名」的不对称暴露无遗——正是 RFA 要治理的问题。

---

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | ChatMuse: Supporting In-Person Small-Group Conversation Experience with a Proactive Assistive AI Agent in Mixed Reality |
| Authors | Shaoze Zhou, Joaquin Frangi, Diana Nelly Rivera Rodriguez, Rawan Alghofaili, Janet G. Johnson, Lingyao Li, Renkai Ma, Christine Lisetti, Chen Chen (Florida International University, UT Dallas, University of Michigan, University of Cincinnati, University of Arizona) |
| Venue | UIST '26 — 39th Annual ACM Symposium on User Interface Software and Technology, Detroit, MI, USA, November 02–05, 2026; Article 122, 19 pages |
| DOI | 10.1145/3830398.3830487 |
| Preprint | arXiv:2607.18556v4 [cs.HC], 9 Aug 2026 |
| Venue rank | CCF-A (HCI); acceptance rate 252/1,259 ≈ 20% |
| Study scale | Formative study N = 10 (two groups of three, one of four); evaluation N = 18 in six groups (five groups of three, one of four); three 15-minute sessions per group; 209 and 271 AI-generated rationales analyzed |

## 2. Research Topic and Motivation

**The topic.** In-person small-group conversation is both a core social practice and a chronically difficult one: participants must manage turn-taking, read nonverbal cues, find things to say, and adapt to a moving target of "what the group needs now." ChatMuse asks how a **proactive AI agent delivered through a mixed-reality headset** can support *one member* of such a conversation in real time, by analyzing everyone's verbal and nonverbal behavior and surfacing behavioral suggestions only to the wearer. The paper is explicit that this is a **design exploration of a new interaction space**, not a hypothesis test of a mature system.

**Why it matters.** The paper grounds the problem in well-established group-dynamics theory: the "many minds problem" — communication and interaction difficulty grows as more participants join, making turn-taking, listening, and disclosure harder. Small groups reduce each person's airtime, obscure backchannel feedback, and amplify misinterpretation of nonverbal signals, especially for people who are shy, socially withdrawn, or unfamiliar with the topic. MR headsets with passthrough now make it technically possible to see the physical room while augmenting it, which creates a new design opportunity: an agent that can perceive the group's state and quietly coach one member *during* the conversation rather than coaching them afterward.

**The gap attacked.** Prior conversational support split into two regimes that both miss the target. Post-hoc coaching cannot change a conversation as it happens; text-chat assistants lack the embodied texture of in-person talk. Within MR, most work addressed **dyadic** conversation — extracting keywords, summarizing context, suggesting utterances — and the paper argues that generalizing these designs to groups is not a simple scaling step because a group wearer must attend to *multiple* partners and navigate participation inequality. The specific untested question is whether live proactive guidance helps in groups, and critically **how it should be presented** so that it does not occlude the very human cues the agent coaches the user to read.

**Why this platform and setting matter.** The choice to support *one* wearer inside an *unmodified* group is the paper's most consequential design decision. The other two or three participants wear nothing and are not directly helped, yet the system still senses them. This is an honest deployment scenario — MR support in the real world will arrive one headset at a time — but it also creates a social and ethical surface the paper only partly reckons with: a capability asymmetry inside the group, and bystander sensing to serve someone else's coaching. For RFA, this asymmetry is the single most useful thing about the paper, because it sharpens the contrast with a design in which authority and protection are distributed to *every* member.

**Why it is a UIST paper.** The contribution is a working system, a pipeline design that lets an LLM agent interpret verbal and nonverbal context, and a mixed-methods characterization of a new interaction space. This — feasibility plus design exploration with principles extracted — is the characteristic UIST systems-paper argument, and it is why the venue endorsement matters for RFA's own UIST targeting.

## 3. Research Questions

The paper separates formative and evaluative questions.

**Formative study (Section 3):**
1. How should proactive support be designed, and how can it facilitate in-person group conversation experiences? (RQ1)
2. What types of information are needed to support in-person group conversations? (RQ2)

**Evaluation (Section 5):**
3. How does real-time conversational support information influence participants' engagement and contributions? (RQ1) — this asks about observable participation and subjective engagement, not just liking.
4. How does the feedback-enhancement pipeline affect ChatMuse's ability to support participants? (RQ2) — a component-comparison question that isolates whether learning from the wearer's reactions actually improves support.
5. To what extent does the placement of the MR overlay provide support without causing distraction or occlusion? (RQ3) — the presentation question, treated as a first-class research question rather than an implementation detail.

## 4. Study Design and Method

**Formative study.** Ten participants (age M = 25.5, SD = 3.5) were organized into two groups of three and one group of four, designated FG# with participants FP#. Each group completed three phases. Phase 1 was onboarding: demographic questionnaires plus the **Interpersonal Communication Skills Inventory (ICSI)**, included so qualitative data could be interpreted against participants' baseline communication skills. Phase 2 was a focus group around two guiding questions: when group conversation dynamics typically deteriorate and what strategies participants use; and when information support would be useful and how it should be designed. Phase 3 was participatory design with two **provotypes** on Meta Quest 3S: PT1, a Wizard-of-Oz prototype in which a researcher controlled support from a dashboard, and PT2, a prototype in which the wearer typed questions answered by GPT-4o-mini. The overlay was positioned roughly 70 cm in front of the user, aligned with headpose, following Meta's MR guidelines. Groups discussed open-ended topics — a Christmas trip in California and AI's reshaping of work — with topic assignment counterbalanced across groups to prevent carry-over. Analysis used thematic analysis with deductive codes from the RQs and inductive codes, performed by two researchers, with first-person and third-person recordings as reference.

**From formative findings to design considerations.** The formative analysis converged on four themes and yielded three design considerations. **DC1**: deliver proactive support when conversations stall, drift off topic, or participants lack direction or familiarity — because support at the wrong moment is disruptive. **DC2**: preserve conversational ownership while integrating verbal and nonverbal context to offer summaries, clarifications, overlooked aspects, and others' perspectives. **DC3**: make MR support easily consumable while keeping critical nonverbal cues unobstructed, because overlays that occlude partners destroy the channel the system is meant to coach. One formative quote captures DC2 exactly: a participant said the support made them feel they could "contribute my part of the conversation" rather than being pushed.

**System architecture.** ChatMuse runs two pipelines. The **feedforward inference pipeline** maintains a "group conversation context" and uses a pre-trained LLM to decide proactively whether to intervene and to generate suggestion text. The **feedback enhancement pipeline** estimates a usefulness score from the wearer's subsequent gaze and uses it to improve later support. Every invocation uses a role prompt (PT_role) and an inference prompt (PT_inf); PT_role defines the agent's role and the four types of support, PT_inf aggregates the evolving conversational cues.

**Sensing setup.** The system uses Meta Quest Pro for built-in eye tracking, an Orbbec Femto Bolt RGB-D camera with Azure Kinect multi-person pose tracking for the non-wearers, and an external microphone processed by Azure real-time transcription and speaker diarization to produce timestamped, speaker-labeled transcripts. Headpose is used as a proxy for visual attention, justified by prior evidence of high horizontal-direction accuracy; the paper acknowledges that true multi-user gaze tracking remains hard. Each **conversation episode** — tracked data while one participant speaks — stores speaker, speech, start/end timestamps, speech emotion, and attention formation. Speech emotion covers Ekman's six basic emotions plus neutral, classified by a pretrained model reporting 83.79% benchmark accuracy. Attention formation is a directed graph, serialized as JSON, in which an edge from speaker A to B is assumed when the horizontal angle between A's gaze direction and the A→B vector is under 30°.

**Usefulness and rendering.** The usefulness score u is defined as the ratio of the wearer's gaze duration on the overlay t to the expected reading time T, with T = 60N/wpm, N the word count and wpm = 238 words/min from published adult silent-reading rates. Support is limited to 50 words, structured as bullet points with example phrases. Rendering is rule-based: if the content names a specific partner, the overlay is placed above that partner's head; otherwise, when the wearer looks at a partner the overlay goes above that partner's head, and when the wearer is not looking at anyone it sits in front of them along their gaze direction — a placement logic designed specifically to preserve eye contact.

**Evaluation design.** Eighteen participants (age M = 26.1, SD = 4.0) were organized into six groups: five groups of three and one of four. One member per group wore the headset; P18 withdrew after an unexpected event and a researcher filled the unsupported-partner role without joining the post-study focus group. After a training session and eye-tracking calibration, each group completed three conditions in order counterbalanced by a **Latin square**: C_baseline (passthrough only, isolating the headset effect), C_NoFeedback (ChatMuse with the feedback-enhancement pipeline disabled), and C_ChatMuse (both pipelines active). Groups discussed three topics — T1 AI and future careers, T2 Caribbean winter-break travel, T3 VR in healthcare — chosen to be open-ended and to require domain knowledge, hence to introduce friction. Each session lasted about 15 minutes.

**Measures and analysis.** After each session all participants completed NASA-TLX; wearers additionally completed the System Usability Scale. Wearers rated five Likert statements (Q1–Q5), non-wearers Q1–Q3; Q4 and Q5 compared C_ChatMuse against C_NoFeedback on content usefulness and proactivity. A final focus group supplied interpretive depth. Quantitative questionnaires were analyzed with the Friedman test (α = .05); qualitative data with thematic analysis and deductive/inductive coding. Three objective measures were computed: **proactive rate** (support decisions / agent invocations), **participation inequality** (standard deviation of each participant's share of total speaking time), and **support adoption score** (maximum cosine similarity between embeddings of example speech and the wearer's subsequent utterances, using all-MiniLM-L6-v2), compared between conditions with Tau-U analysis (α = .05). Results were further grounded in **209 and 271 textual rationales** generated by C_NoFeedback and C_ChatMuse respectively.

## 5. How the Argument Is Made

**Argument 1 — Support helps, with participant-level control.** The within-subject design is the anchor: every wearer experiences all three conditions, so differences in engagement and contribution are attributed with participant-level control rather than cross-group confounds. The paper reports **seven benefit themes** and directional Q1 responses. Notably, it is candid that SUS and NASA-TLX showed **no significant differences**; the benefit claim rests on subjective engagement ratings and qualitative testimony, not on workload or usability effects. This honesty actually strengthens credibility while narrowing the claim.

**Argument 2 — Presentation must preserve the sensed channel.** The overlay-placement finding is argued from functional interdependence: the agent senses nonverbal cues and coaches the wearer to attend to them, so occluding a partner's face would destroy exactly the resource being coached. This is why the design places text above the head and adapts it to the current speaker — an argument from the *purpose* of the system, not from preference data alone.

**Argument 3 — Proactivity must be earned.** ChatMuse acts without being asked, which risks intrusiveness. The paper's evidence that proactivity is acceptable rests on two things: high proactive rates (87.98% SD 8.57% for C_NoFeedback; 89.91% SD 6.83% for C_ChatMuse) that the agent deliberately *withholds* at appropriate moments, and the adaptive loop that makes suggestions track the wearer's behavior. The claim is therefore conditional: proactivity works when the agent demonstrably reads the room.

**Argument 4 — Component decomposition via the feedback loop.** The A/B/C ladder (baseline / no-feedback / full) mirrors RFA's own decomposition logic. By disabling only the feedback-enhancement pipeline in C_NoFeedback, the paper can attribute improvements in participation inequality and support adoption specifically to learning from the wearer, rather than to MR support generically.

**Evidentiary character.** This is feasibility plus design exploration. The statistics are modest and mostly directional; the interpretive weight is carried by focus groups and the 209/271 rationale corpus. A careful reader should treat the seven benefits as grounded qualitative themes and the Tau-U/Friedman results as supporting signals, not confirmatory tests.

## 6. Findings

1. **Seven benefit themes.** Across focus groups and rationale analysis: reduced conversational friction (P5, P7, P11), support in providing summarized context (P4), access to essential background information (P7), support in starting a new topic (P7, P17), emphasizing the context of the conversation (P17), assistance in extending current discussion topics (P14), and serving as a source of inspiration (P14). Participants described the system as an "assistive tool or assistive agent" (P17) and valued having "full options" they could read, ignore, or adapt into their own words. The G3 focus group specifically highlighted friction reduction and ice-breaking use.

2. **Proactivity is frequent but deliberately gated.** Proactive rates were high in both conditions, but the agent's rationales show it often chose *not* to intervene — for instance, reasoning that a participant had taken the floor and it was appropriate to listen, or that the wearer was already actively engaged and needed no support. Participants' preferences diverged: some wanted more frequent support, others found messages changing "too frequently," and one worried when support did not arrive.

3. **Feedback enhancement improves grounding and contribution.** Table 1 shows participation inequality reduced in all six groups under C_ChatMuse relative to C_NoFeedback (e.g., G5 from 31.43% to 7.96%; G4 from 16.51% to 2.80%). Support adoption scores rose in every group, with significant Tau-U effects for G3–G6 (e.g., G3 0.35→0.50, τ = .55, p = .008; G6 0.47→0.61, τ = .49, p < .001; G1–G2 non-significant). Rationale analysis shows C_ChatMuse became moment-grounded — "P4 expressed uncertainty about Aruba's location" — whereas C_NoFeedback stayed topic-level — "the conversation is focused on safe and stable Caribbean destinations."

4. **Placement works but lags fast attention shifts.** Most participants were satisfied, and non-wearers generally could not detect odd head movements from the wearer. However, wearers P7 and P14 reported that text lagged behind rapid gaze changes, wanting the overlay to "move on him with a transparent view." This is a concrete failure mode of the design principle DC3 under dynamic attention.

5. **No workload or usability penalty, but no measurable gain either.** SUS and NASA-TLX did not differ significantly across conditions, while Q1 responses favored support. The pattern suggests perceived benefit without measurable cost, which is a weaker but still meaningful result for a design-exploration paper.

## 7. Contributions

The paper contributes (i) **ChatMuse**, a working MR system providing private, AI-driven support for in-person small-group conversation; (ii) a **pipeline design** that represents group conversation contexts for an LLM agent, integrating verbal and nonverbal behavior through reasoning; and (iii) a **mixed-methods understanding** of how AI can leverage complex context to support group conversants, including the seven benefit themes and the three design considerations that shaped the system. For UIST specifically, the contribution is also a demonstration that a proactive agent in a live group setting is feasible and designable — a venue-level endorsement of the topic area RFA targets.

## 8. Critique, Limitations, and Open Questions

- **Asymmetric support and bystander sensing.** Only the wearer is helped, yet all participants are analyzed. The paper does not study what the capability asymmetry does to group fairness, and it does not center the consent of the two or three non-wearing participants whose behavior feeds guidance aimed at someone else. This is the most consequential omission for RFA.

- **No user-side governance of the agent.** The wearer can ignore suggestions, but there is no model of the wearer *governing* the agent — muting it, limiting its sensing, or revoking its authority. Proactivity is accepted or endured, not negotiated. This is precisely RFA's design space.

- **No public attention channel.** MR support whispers privately to one person; it never publicly singles anyone out. The harms RFA targets — being named, gazed at, or otherwise exposed in front of the group — are absent from ChatMuse's interaction space, so the paper cannot speak to them.

- **Thin causal statistics.** With six groups and primarily qualitative data, and no significant SUS/TLX differences, the benefit claims are directional. The paper presents itself honestly as design exploration, but readers should not cite it as conclusive efficacy evidence.

- **Narrow nonverbal modeling.** Only speech emotion and attention formation are modeled; hand gestures and f-formations are explicitly out of scope, and headpose is a proxy for gaze. Sixteen-minute-scale conversations are also out of scope, with longer conversations untested.

- **Hardware confounds.** The Meta Quest Pro's bulky form factor and low-quality passthrough obscure the wearer's eyes and upper face, which the authors note may distort the conversation partners' experience; the baseline condition is used to isolate this, but the effect on partners remains partly unmeasured.

## 9. Relevance to the RFA Project

| RFA element | Grounded in this paper |
|---|---|
| Venue legitimacy for "proactive agent + group conversation" | A UIST '26 paper in exactly this space — direct evidence that RFA's home venue embraces the topic |
| "Who benefits / who is exposed" asymmetry | ChatMuse's one-supported-member model sharpens RFA's opposite commitment: authority and protection for every member |
| Presentation/visibility principle | "Support must not occlude human cues" is analogous to RFA's refusal-visibility principle: a refusal must not occlude the social reality the group relies on |
| Adaptive loop (behavior → future support) | Methodological inspiration for RFA's log-driven analysis of refusal patterns feeding system tuning |
| Component-decomposition experiment | The baseline / no-feedback / full ladder is the template for RFA's A/B/C ungated / static-grant / dynamic-refusal design |
| Conversation ownership and locus of control | The paper's explicit concern that support not become a script maps directly onto RFA's requirement that facilitation be grantable and revocable rather than imposed |

The primary relevance is **venue and topic endorsement**. RFA targets UIST 2027 with a robot that proactively intervenes in group discussion; ChatMuse establishes that UIST '26 accepted precisely a proactive-agent-in-group-conversation paper, with a rigorous formative-plus-evaluation structure. This lowers the rhetorical cost of arguing that RFA's topic belongs at the venue.

The secondary relevance is **contrast**. ChatMuse helps one person contribute through a private channel and creates a capability asymmetry; RFA asks the orthogonal question of who may direct the group's public attention and how members refuse it. Setting these side by side lets RFA state its stance in one sentence: where ChatMuse whispers to one, RFA governs exposure for all. That contrast is especially useful because it is not a criticism of ChatMuse — it was never trying to solve RFA's problem — but a clean differentiation of design objects.

The tertiary relevance is **methodological**. ChatMuse's Latin-square counterbalancing of three conditions, its combination of Likert ratings, standardized workload/usability instruments, objective behavioral measures, and focus groups, and its component-disabling ladder are all patterns RFA can adopt. Its honest reporting of null SUS/TLX results is also a model: RFA should pre-specify its own non-inferiority claim on coordination cost rather than hoping every instrument moves.

## 10. Differentiation and Citation Strategy

**Where to cite.** Related Work (proactive agents for group conversation); Evaluation design (within-subject + focus-group structure); Discussion (private assistance versus public attention governance).

**Differentiation sentence.** *"ChatMuse supports a single wearer's contributions through a private channel; RFA asks the orthogonal question — who may direct the group's public attention, and how members refuse it — shifting from assistive whispering to governable, embodied intervention."*

**Honest boundary.** ChatMuse solves a different problem than RFA. Do not cite it as evidence about groups' fairness, about bystander consent, or about public exposure — none of these are its concerns. Its value is as the current UIST benchmark for proactive intervention in live conversation and as a foil that makes RFA's commitment to universal authority and protection legible. Also note that RFA's between-subjects controlled design is deliberately stronger on causal claims than ChatMuse's within-subject qualitative-leaning design; this is worth stating explicitly rather than implying equivalence.

## 11. What a Careful Reader Should Take Away

The durable lesson is that **proactivity in a group is a design problem about distribution, not just about timing**. ChatMuse shows that an agent can intervene helpfully and frequently without being resented, provided it reads the room and lets the user keep ownership of what is actually said. But it also shows that helpfulness delivered to one member through a private channel does not settle who gets helped, who gets sensed, or who bears the social consequences. RFA's central move — making authority collectively granted and individually refusable — is a direct answer to a distribution question ChatMuse leaves open.

A second lesson is the **functional-interdependence argument for placement**. The overlay must not occlude the face because the face is what the agent coaches the user to read. Transposed to RFA, the refusal interface must not become a new public event: the robot's post-refusal behavior should be quiet and non-attributable, preserving the group's social reality rather than replacing it with a spectacle about the refusal. This is a design constraint that follows from the system's own purpose, and it is more persuasive than an appeal to politeness.

A third lesson concerns **what counts as evidence in this venue**. ChatMuse's strongest claims are qualitative and grounded in participant rationales; its standardized instruments returned null effects. For RFA, this suggests that measures of *felt* freedom and *perceived* exposure — not just task performance — will be the sensitive ones, and that a careful non-inferiority argument on coordination cost is the right way to handle the likely possibility that adding governance does not dramatically change group outcomes.

Finally, the paper marks a boundary in the field. MR assistance can improve one person's participation without ever touching the politics of public attention. As robots move from headsets into shared physical space, assistance becomes intervention, and intervention becomes something that can be directed at a person. ChatMuse stops at the threshold of that problem; RFA begins there.

## 12. Source Note

Compiled from the full text of arXiv:2607.18556v4 (9 Aug 2026), which matches the UIST '26 publication record (DOI 10.1145/3830398.3830487). All study specifics — formative N = 10; evaluation N = 18 in six groups; Latin-square counterbalanced conditions C_baseline / C_NoFeedback / C_ChatMuse; topics T1–T3; 15-minute sessions; NASA-TLX and SUS; Q1–Q5; Friedman and Tau-U analyses; proactive rates 87.98%/89.91%; seven benefit themes; 209 and 271 rationales; Table 1 values; the six stated limitations — are taken from that text and may be quoted. Full author affiliations, appendices B–F, and exact survey item wording remain in the PDF and should be checked before reproducing tables verbatim.

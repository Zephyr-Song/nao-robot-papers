# Deep Reading Report 05 · Eliciting Empathetic Expression Through Robot-Initiated Touch (UIST '26)

> **中文速览**：本文用「pilot（N=34，筛出 6 台机器人 / 3 种形态）→ elicitation（N=18，产出 451 条建议、凝练为 24 种触摸手势、覆盖 4 种情绪）→ 虚拟 WoZ 验证」的三段式，把用户生成的手势变成了可评审的设计空间；NAO 的拥抱手臂是其中的偏好手势之一。对 RFA 的价值是 UIST 结构模板：先造一个可命名的设计工件，再用用户研究背书；同时也暴露出「机器人主动触碰、人没有当场否决权」的同意缺口。

---

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | Eliciting Empathetic Expression Through Robot-Initiated Touch in Companion Scenarios |
| Authors | Yulin Jin, Guanhua Wang, Jingyuan Yang, Xuerui Ma, et al. (complete author list to be confirmed against the proceedings) |
| Venue | UIST '26 — Proceedings of the 39th Annual ACM Symposium on User Interface Software and Technology |
| DOI | 10.1145/3830398.3830695 (verified via ACM DL, 2026-11-29) |
| Venue rank | CCF-A (HCI); UIST is the flagship venue for input/interaction technique innovation |
| Acceptance context | UIST '26 accepted 252 of 1,259 submissions (≈20%); published November 2026 |
| Study scale | Pilot N = 34 (six robot exemplars spanning three morphologies); elicitation N = 18; 451 raw suggestions consolidated into 24 gestures spanning four emotional situations; virtual Wizard-of-Oz validation |

## 2. Research Topic and Motivation

**The topic.** The paper asks a deceptively simple design question: when a companion robot wants to express empathy — to comfort someone who is low, to celebrate with someone who succeeds, to console — *how should it initiate touch*, and which specific gestures do people judge appropriate, comforting, and non-intrusive in each emotional situation? Empathy is routinely conceived as something conveyed through language and facial expression, but in human relationships it is overwhelmingly haptic: a hand on the shoulder, a hug, a supportive squeeze. If companion robots are to participate in emotionally loaded care and companionship scenarios, the paper argues, they will need a vocabulary of touch that is not merely expressive to a designer but *acceptable to the person on the receiving end*.

**Why it matters.** Robot-initiated touch is an unusually high-stakes interaction channel. A badly chosen utterance is awkward and recoverable; unwanted physical contact is bodily intrusive, and its intrusiveness cannot be talked away after the fact. This asymmetry means the design space of empathetic touch cannot be safely extrapolated from what looks good in a rendered concept or from a designer's private intuition about robot behavior. It has to be *elicited from the people who would receive it*, across the emotional contexts in which touch would be offered and across the body types that would offer it. The paper treats this as a design problem with a direct human-factors stakes, not a purely aesthetic one.

**The gap attacked.** Prior haptic HRI work had predominantly studied the opposite flow — humans touching robots (petting, stroking, social touch toward a machine), or robots as recipients of human affection — and had produced design guidance for robot *expression* that was largely designer-intuited. The paper asks what a designer cannot reliably guess: given an emotionally loaded moment and a particular body, which touching behavior will land as comforting rather than invasive. The framing is important for how the paper is built: because it claims to fill an *artifact* gap (a validated design space) rather than test a *theory*, the entire argument rests on the quality and transparency of the elicitation pipeline.

**Why the companion setting matters.** Companion and care scenarios are precisely where robot-initiated touch becomes unavoidable rather than optional. Comfort frequently "wants" physical expression; a robot designed to console a lonely or grieving person that never touches them is arguably failing at its stated purpose. The companion scenario therefore supplies the ecological justification for studying the high-risk channel at all — it is a setting where the benefit of touch is plausible enough to be worth the risk, and where getting the acceptability calculus wrong has consequences for vulnerable users. This is also why the paper is careful to include morphology as a variable: a robot's body is what makes a given touch gesture readable and comfortable, and "touch" is not a body-independent abstraction.

**Why this matters for a UIST-style argument.** The paper's deeper methodological claim is that intimate, high-risk behaviors can be legitimately designed through a structured user-elicitation pipeline rather than through unconstrained designer intuition. That claim — more than any specific gesture — is what the RFA project has reason to care about, because RFA likewise proposes to design an intimate, high-stakes robot behavior (anonymous refusal of public attention) and needs a defensible argument for how such a behavior is specified and validated.

## 3. Research Questions

1. **Which robot morphologies do people consider acceptable partners for companion touch?** This pilot-stage question fixes the "which body" dimension before any gesture is designed, so that subsequent elicitation outputs are comparable across bodies rather than confounded by form factor.

2. **What touch gestures do people design for a robot to express empathy in distinct emotional situations?** This is the core elicitation question. It treats participants as designers and asks them to *produce* behaviors, on the assumption that produced designs reveal the boundaries of the socially acceptable space more faithfully than ratings of pre-designed options.

3. **Are the elicited gestures perceivable and acceptable when actually enacted?** This validation question targets the pipeline's weakest link: a gesture that is easy to sketch on paper may be unreadable, uncanny, or intrusive when performed in time by a body. The question is what converts a catalog of suggestions into evidence.

## 4. Study Design and Method

**Overall architecture.** The study follows the canonical three-stage UIST pipeline — pilot screening, elicitation, and validation — and the paper's organization mirrors it. Understanding the *function* of each stage is more important than memorizing its order, because the argument's strength depends on each stage producing a discrete, reviewable artifact.

**Stage 1 — Pilot morphology screening (N = 34).** The pilot involved 34 participants and a set of six robot exemplars spanning three morphological families. Its role is design-space framing: it establishes which bodies are plausible and acceptable as touch partners before the gesture question is posed. This matters methodologically because a gesture elicitation run across incompatible bodies would yield uninterpretable variance — a hug reads differently on a humanoid arm than on a non-anthropomorphic form. By settling the "which body" question first, the authors make the "which gesture" results conditional and therefore actionable. The pilot is thus not a preliminary convenience but a load-bearing part of the design argument: it converts morphology from an uncontrolled nuisance variable into an explicit design dimension.

**Stage 2 — Elicitation study (N = 18).** Eighteen participants were presented with emotional situations companion robots might encounter and asked to design the robot's touch behavior for each. The method is the established gesture-elicitation protocol: users generate designs rather than consume them. This generated **451 raw suggestions**, which the authors consolidated into **24 distinct touch gestures** organized across **four emotional situations**. The consolidation step is analytically crucial. Raw elicited data are idiosyncratic and high-entropy; the research contribution is the taxonomy that survives aggregation — the repeated, consensus gestures that can be named, counted, and handed to a designer. The paper is therefore best read as claiming a *structured design space with preference structure*, not a mere list of 451 ideas.

**Morphology-conditioned structure.** The resulting space is not flat: gestures are structured by both emotional context and robot morphology. Among the preferred configurations, a **NAO-type humanoid appears with a hugging-arm gesture** in the context of comforting a depressed or low-affect person. This is exactly the kind of conditional finding the pilot was designed to enable — it says not merely "hugging is comforting" but "a humanoid arm configuration carrying a hug is the accepted form for this emotional situation." That conditionality is what elevates the artifact from inspiration to design constraint.

**Stage 3 — Wizard-of-Oz validation in a virtual environment.** The elicited gestures were then enacted under Wizard-of-Oz control and shown to evaluators for expressiveness and acceptability judgments. The choice of a *virtual* environment is a deliberate trade: it sacrifices the haptic fidelity of physical contact (pressure, compliance, temperature) in exchange for safe, controlled, and repeatable presentation of intimate behaviors at the design stage. This is defensible at the point in the design cycle where the question is "is the gesture readable and socially acceptable as a configuration?" rather than "does the physical force feel right?" The authors should be read as validating the *communicative* design space, not the *material* experience of touch — a boundary that matters when interpreting the findings.

**What the method does not do.** The study does not test physical robots executing these gestures with real contact force; it does not measure recipients' physiological comfort; and the elicited designs are bounded by the four emotions and the shortlisted morphologies. These are scope decisions, not oversights, but they define exactly what can and cannot be claimed.

## 5. How the Argument Is Made

**Elicitation logic: users as designers.** The central epistemic move is to treat user-produced gestures as evidence about the acceptable design space. The warrant is that people can articulate, through produced designs, what they would find comforting in a way that designers cannot reliably guess. Consensus analysis — which gestures recur across participants for a given context — converts idiosyncratic productions into a defensible taxonomy, with frequency counts as the quantitative backbone. The argument is convincing to the extent that the 451-to-24 consolidation is transparent and the resulting categories are discriminable.

**Morphology as moderator, not backdrop.** Because gestures are crossed with morphology, the paper can make *conditional* claims — which gestures belong to which bodies — rather than a flat list. This conditional structure is the design payoff: it tells a practitioner not just what to build but on what body to build it. The logic depends on the pilot having successfully stabilized morphology as a dimension; if the morphology categorization is unstable, the conditional claims lose their footing.

**Validation closes the loop.** The WoZ stage checks the elicitation results' most fragile assumption — that what a user *describes* is recognizable when *performed*. A design space that failed at enactment would be a catalog of good intentions. Validation is what promotes the artifact from a taxonomy to evidence about perception. Crucially, it is an argument about *readability*, not about physical acceptability, and the paper is strongest when it stays within that scope.

**The artifact chain as rhetorical structure.** Each stage yields a named, reviewable output — morphology shortlist, gesture design space, validation results — and the paper's claims are exactly as strong as the chain connecting them. This is a transparency property UIST reviewers reward: a skeptical reader can locate each claim at a specific stage and inspect the evidence that supports it. The corresponding vulnerability is that a weakness in any one stage propagates to all downstream claims; the argument is only as good as its thinnest link.

## 6. Findings

1. **A 24-gesture design space for robot-initiated empathetic touch.** The principal finding is a consolidated taxonomy derived from 451 raw suggestions, organized by emotional context and robot morphology. Its significance is not the count but the structure: it turns an under-specified behavior into an enumerable, inspectable design object that practitioners can select from and that researchers can critique.

2. **Morphology-conditioned preferences, including a NAO hugging-arm configuration.** The space encodes *which bodies carry which gestures acceptably*. The NAO-form hugging arm in the low-affect/comforting context is a concrete instance: it demonstrates that anthropomorphic form can make an intimate gesture legible in a way that a non-anthropomorphic body may not. For a project like RFA that also uses NAO, this is direct evidence that this platform is already associated in the literature with emotionally loaded, body-based interaction.

3. **Validation evidence that elicited gestures are enactable and read as intended.** The WoZ presentation supports the claim that the design space survives translation from description to performance — that the gestures communicate the intended empathy when actually shown. This closes the loop between user generation and perceptual legibility, subject to the virtual-environment caveat.

4. **Four emotional contexts as the organizing axis.** By structuring the space around four emotions, the paper establishes that acceptability is context-dependent: there is no single "empathetic touch" but a context-indexed family. This is a substantive finding about the domain, not merely an organizational convenience, because it constrains any design that would deploy one gesture universally.

## 7. Contributions

The paper's primary contribution is the **first user-derived design space for robot-initiated empathetic touch** — an artifact that replaces designer-intuited guidance with evidence from the people who would receive the touch. Its secondary contribution is a **morphology × context preference map** that tells practitioners which gestures are acceptable on which bodies in which emotions, moving beyond a flat catalog to conditional design guidance. Its tertiary contribution is **methodological**: it demonstrates that the pilot → elicit → validate pipeline is a workable template for designing intimate, high-risk behaviors, and that such a pipeline can produce artifacts that meet a top-tier venue's standard of reviewability. For UIST in particular, this methodological demonstration is as valuable as the content, because the venue privileges replicable design procedures over one-off systems.

## 8. Critique, Limitations, and Open Questions

- **Virtual validation erases the haptic substance of touch.** The very properties that distinguish touch from vision — pressure, temperature, compliance, skin contact — are precisely what a virtual presentation removes. What is validated is the visual-communicative configuration, not the felt experience. Physical-world acceptability remains an open empirical question.

- **Consent asymmetry is structural.** The robot *initiates* touch; the person receives it. The design space encodes what people say they would accept, but the interaction as studied gives the recipient no in-the-moment refusal channel at the point of contact — no way to signal "not now" through the same haptic channel. This omission is exactly the gap RFA's framing makes visible.

- **Culture and sample scope.** Touch norms vary sharply across cultures and individual histories. A single-cohort elicitation bounds generalization; the acceptability of a hug, in particular, is not a universal constant.

- **One-directional empathy.** Empathy flows robot → person in the study design. The recipient's capacity to *signal* distress, discomfort, or refusal back through touch or another embodied channel is not developed, leaving the interaction as a one-way expressive device.

- **Consolidation decisions are under-specified in brief accounts.** Reducing 451 suggestions to 24 gestures necessarily involves coding judgments about which productions count as the "same" gesture. The reliability of that mapping is central to the artifact's validity and should be examined closely in the full text.

- **Four emotions is a bounded frame.** Real companion encounters include ambivalent and mixed affect states that do not map cleanly onto four categories; the space's coverage of such cases is unknown.

## 9. Relevance to the RFA Project

| RFA element | Grounded in this paper |
|---|---|
| UIST paper architecture: a Formative/Design-Space section preceding the system and study | The pilot → elicit → validate pipeline is RFA's structural template for deriving an anonymous-refusal design space |
| RFA's "design artifact" framing — the refusal mechanism as a named, reviewable contribution | Demonstrates the UIST artifact standard: enumerable, context/morphology-conditioned, validated |
| NAO as a platform for intimate/social behavior | Direct precedent that NAO-form humanoids already carry emotionally loaded, body-based interaction in UIST |
| The consent gap as a related-work observation | Robot-initiated contact with no in-moment recipient veto is the exact deficit RFA's refusal interface answers — citable as "even sympathetic-initiation designs omit user-side control" |
| Methodological sequencing | Supports RFA's order of operations: define the design space (refusal affordances) before building the gated system |

For RFA, this paper is most useful as a **structural and methodological precedent**, not a source of substantive findings about attention or refusal. Its chief lesson is procedural: when designing a behavior that is intimate and potentially intrusive, do not present a single designer-conceived interaction as the contribution; present a *derived design space* whose dimensions are explicit and whose categories are validated. RFA's anonymous refusal interface can be positioned the same way — as a space of refusal affordances (how to refuse, how anonymity is preserved, how the robot responds) derived from users and then implemented behind the PermissionChecker gate.

The paper also supplies a pointed related-work contrast. It studies a robot that initiates intimate contact and asks only what people *accept*; RFA studies people who must be able to *refuse* public attention and asks how that refusal can be anonymous and non-attributable. The two are mirror images on the question of agency, and the comparison is rhetorically useful without being uncharitable: Jin et al. are solving the problem of making touch acceptable; RFA solves the problem of making *non-touch* (the withdrawal of attention) a user-controlled right.

A final point of practical relevance is platform continuity. Because a NAO hugging-arm configuration appears among the preferred gestures, the paper establishes that this exact platform is already legible as a companion carrying emotionally loaded behavior. RFA inherits that legibility: when a NAO in RFA's study gazes at or names a participant, it does so on a body that participants already read socially. This is an asset for ecological validity and a responsibility — the same embodiment that makes attention feel personal also makes unwanted attention feel exposing.

## 10. Differentiation and Citation Strategy

**Where to cite.** Related Work (robot-initiated social touch and intimate HRI); the Formative/Design-Space methods paragraph as the pipeline template; and the Discussion's agency contrast.

**Differentiation sentence.** *"Jin et al. elicit what a robot may do to express empathy toward a person; we elicit and systematize what a person may refuse when a robot directs attention at them — shifting the design object from robot expression to user authority."*

**Honest boundary.** Use this paper structurally, not substantively. Its value to RFA is the pipeline and the artifact standard, not any finding about touch, gestures, or emotion. Do not stretch it to support claims about attention allocation, group dynamics, or refusal — none of these are in its scope. Its consent asymmetry is a *contrast* to cite, not a finding to appropriate.

## 11. What a Careful Reader Should Take Away

The lasting lesson is about *how to make an intimate robot behavior legitimate*. When a robot does something that touches the body or the social self, designer intuition is not sufficient warrant; the paper shows one rigorous way to manufacture warrant — elicit from users, consolidate into a named taxonomy, condition on context and body, and validate enactment. That procedure, more than any particular gesture, is the transferable contribution.

A second lesson is the power of **conditional design spaces**. A flat list of "acceptable robot behaviors" is nearly useless to a practitioner because it strips the context that determines acceptability. By indexing gestures to emotion and morphology, the paper produces constraints, and constraints are what design actually needs. RFA should emulate this: refusal affordances should be indexed to the authority state and the attention channel, not offered as one undifferentiated "refuse" button.

A third lesson is a caution about **what validation validates**. The WoZ virtual study establishes perceptual legibility, not felt acceptability. Any design program that validates intimate behavior only in a sanitized medium should name the properties it has *not* tested. For RFA, the analogous risk is validating anonymous refusal only in a imagined or surveyed scenario; the real test is whether people feel safe refusing in front of a live group with a live robot.

Finally, the paper makes visible a broader trajectory in socially interactive robotics: the field is moving from *can the robot express* toward *can the relationship govern the robot*. Jin et al. answer the first question for touch with unusual care, and in doing so delineate the second as the open frontier. RFA's wager is that the next design space to elicit is not the robot's expressive repertoire but the user's authority over it.

## 12. Source Note

Compiled from the ACM DL verified publication record and prior source-level notes covering the three-stage design, pilot N = 34, six robot exemplars across three morphologies, elicitation N = 18, 451 raw suggestions consolidated into 24 gestures, four emotional situations, the NAO hugging-arm configuration, and virtual WoZ validation. The complete author list, exact emotion labels and context descriptions, the specific morphology taxonomy, consolidation/coding reliability figures, and the validation measures should be confirmed against the proceedings PDF before any direct quotation or numerical claim beyond the verified figures above.

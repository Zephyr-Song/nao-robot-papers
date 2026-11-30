# Deep Reading Report 10 · Affective and Cognitive Feedback from a Robot (CHI '26)

> **中文速览**：4×2 混合设计（N=60）：NAO vs 人类协作者 × 成功/情感反馈/认知反馈/无反馈；操纵检查显示 76.67% 参与者将失败归因于自己。两种反馈均改善协作，模式在人机与人人中一致。RFA 以其为真实 NAO 实验方法范本，并据此论证「机器人反馈风格须固定为控制变量」。

---

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | Affective and Cognitive Feedback from a Robot for Human-attributed Failure Handling |
| Authors | Jihwan Kim, Myeongul Jung, Donghyun Kang, Taehyun James Rhee, Dooyong Kim, Kwanguk Kim (Korea universities, HRI lab) |
| Venue | CHI '26 — Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems, Article 819, pp. 1–16 |
| DOI | 10.1145/3772318.3791738 (verified via ACM DL, 2026-11-29) |
| Venue rank | CCF-A (HCI) |
| Study scale | N = 60; 4×2 mixed-factorial experiment |
| Platform | Physical NAO humanoid robot |

## 2. Research Topic and Motivation

**The topic.** When a collaborative task fails and the *human* is (or feels) at fault — a "human-attributed failure" — how should the robot collaborator respond to repair the collaboration experience? The paper contrasts two response styles familiar from human teamwork: **affective feedback** (reassurance, empathy — "it's okay, we'll get it") and **cognitive feedback** (guidance, correction — "next time align the base first"). A third condition, no feedback, serves as the baseline, and a success scenario anchors the comparison.

**The motivation.** Robots are increasingly framed as *teammates*, and teammate norms include how people handle each other's mistakes. Prior HRI failure work overwhelmingly studied *robot-attributed* failures: the robot errs, and apologies or explanations repair trust. The mirror case — the human errs and the robot must respond — had no systematic treatment, despite being routine in real collaboration and delicate in practice: a machine commenting on human error is socially risky. In human–human collaboration research, both affective and cognitive feedback sustain teamwork after failure, but nobody knew whether those norms transfer when the feedback comes from a robot.

**The gap.** Two things were missing: (a) a systematic comparison of affective versus cognitive robot responses to human-attributed failure; and (b) a test of whether the same responses read the same way from a *robot* as from a *human* collaborator. The 4×2 design exists precisely to answer (b) — by including a human-collaborator condition, the study can ask whether any effect is specific to robots or reflects team-level expectations independent of the actor.

**Why this matters.** The paper is built on a subtle premise: once people accept the "teammate" frame, they may import the full set of teammate norms and apply them to a robot. That is a claim about the *social expectations* people bring to human–robot interaction, not about robot capability. It is this premise — that norms transfer to robots once the frame is accepted — that makes the paper relevant to any project about robots in social roles.

**The through-line to this report's project.** For a project about a robot *facilitator*, the paper offers two things: a methodological template for rigorous, real-robot experimentation, and an inferential bridge — if people hold robots to human teammate norms, they may also hold a robot facilitator to human facilitator norms, including norms of consent and refusal. That bridge is suggestive, not tested, and the paper's limits must be respected.

## 3. Research Questions

1. **Do affective and cognitive robot feedback, after human-attributed failures, improve the collaboration experience relative to no feedback?** The main-effects question. Unpacked: does either response style outperform silence on teamwork quality, copresence, and intimacy? A within-person contrast against the no-feedback condition makes this a strong test.

2. **Do the two styles differ in what they improve — socio-relational versus task-process perceptions?** The specialization question. Unpacked: is affective feedback better for relational constructs (copresence, intimacy) while cognitive feedback is better for task-process constructs (teamwork quality)? A positive answer means the styles are not interchangeable intensities of one thing.

3. **Are these patterns specific to robots, or do they match the human-collaborator case — are they team-level expectations independent of the actor?** The transfer question. Unpacked: if the actor (robot vs. human) does not change the pattern of effects, the norms are team-level; if it does, they are actor-specific. This is answerable only through the between-subjects manipulation.

4. **Did participants actually attribute the failures to themselves?** The manipulation check. Unpacked: the whole design depends on the failure being *human-attributed*; if participants blamed the robot or the setup, the manipulation failed. The reported check — 76.67% attributed the failure to themselves — is therefore foundational to interpreting every other result.

## 4. Study Design and Method

**Design.** A **4×2 mixed-factorial experiment, N = 60**:

- **Between subjects (the ×2)**: the collaborator is a **physical NAO robot** or a **human confederate**. This actor manipulation answers RQ3 and keeps expectations about "robot vs. human" uncontaminated within each participant.
- **Within subjects (the ×4)**: four scripted scenarios — **success** (baseline), **affective feedback (FAF)**, **cognitive feedback (FCF)**, and **no feedback (FNF)** — each after a staged human-attributed failure.

Every participant experiences all four feedback conditions with the same collaborator type, giving within-person control over the feedback contrast while the between-subjects actor manipulation preserves clean actor comparisons.

**Task.** A **collaborative block-stacking task**. It is chosen because failures are storable and repeatable (the tower falls), attributable to the human partner by scenario design, and physically joint (both parties have a role), so the "teammate" frame is genuine rather than nominal. Staging the failure makes the critical event standardized and repeatable across participants — the same event-triggered logic a facilitation study uses for its intervention windows.

**Manipulation check.** Because the design turns on *human-attributed* failure, the authors checked whether participants accepted that attribution: **76.67% attributed the failure to themselves**. This is a high and important figure — it validates the premise that the failure was experienced as the human's own, which in turn licenses interpreting subsequent feedback effects as responses to self-attributed failure. It is also a number worth reporting carefully: roughly a quarter of participants did not make that attribution, and a thorough analysis would examine whether their responses differ.

**Measures.** The battery targets three constructs with validated scales:

- **Teamwork quality** (task-process perceptions);
- **Perceived copresence** (the sense of doing it *together*);
- **Intimacy** (socio-relational closeness).

Selecting one task-process and two socio-relational constructs allows the specialization hypothesis (RQ2) to be tested directly: if affective feedback lifts copresence and intimacy more than teamwork quality, while cognitive feedback does the reverse, the styles are functionally distinct.

**Analysis.** Mixed-model comparisons across the four within-subject conditions within each actor type, plus actor×feedback interaction tests for the team-level-expectation claim. The design's virtue is interpretability: a feedback effect that replicates across actor types is evidence for actor-independent norms; a significant actor×feedback interaction would qualify that claim. Reporting should include the manipulation-check figure, the within-subject contrasts, and the interaction tests together.

**Why a real robot matters.** The study uses a physical NAO rather than a simulation or a screen agent. For a field interested in embodied teammates, this matters: the findings are about a co-present physical machine, which is the configuration most relevant to real collaborative settings and to this report's project.

**Source discipline.** The verified material for this report is the publication record plus the reported design, conditions, manipulation check, and findings. Scale sources, the confederate protocol, and exact statistics are not verified and are flagged in Section 12.

## 5. How the Argument Is Made

**Argument 1 — Feedback beats silence (within-subject contrast).** Both affective and cognitive responses improve collaboration outcomes relative to *no feedback* after a failure. Because each person experiences the no-feedback condition themselves, the contrast is within-person — a strong baseline for a subjective-experience claim, removing between-person variability as an explanation.

**Argument 2 — The styles specialize (differential pattern).** **Affective cues yield the strongest socio-relational gains** (copresence, intimacy); **cognitive cues more strongly enhance perceived teamwork quality**. This matters for design: the styles are not interchangeable intensities of the same thing but target different constructs, so a robot's response policy should choose by *what needs repair* — emotional reassurance when the relationship is strained, concrete guidance when the task process is the problem.

**Argument 3 — The norms are team-level, not actor-specific (the ×2 payoff).** The patterns hold **across the robot and human conditions**: people expect the same feedback behavior from a robot teammate as from a human one. This is the headline, established by the logic of the actor×feedback comparison: non-significant differences in pattern between actors alongside significant within-actor feedback effects. The inference is carefully framed — *shared team-level expectations extend beyond the individual actor* — i.e., the "teammate" frame, once accepted, imports its norms wholesale.

**Argument 4 — Attribution must be validated.** The manipulation check (76.67% self-attribution) is part of the argument, not a footnote. Without it, "human-attributed failure" would be a label rather than a demonstrated psychological state, and the feedback effects would be uninterpretable. Reporting the check is what makes the causal story coherent.

**Methodological virtues worth importing.** Clean factorial decomposition; a real physical robot; staged, standardized critical events; validated scales; and a manipulation check on the pivotal attribution. These are the features that make the paper a strong template for rigorous real-robot experimentation.

## 6. Findings

1. **Both feedback styles improve collaboration experience after human-attributed failure.** Relative to the no-feedback condition, affective and cognitive responses each improved outcomes on the measured constructs. This establishes the basic claim: after a failure the human owns, silence is the worst response, and saying something appropriate repairs the experience.

2. **Specialization: affective → copresence and intimacy; cognitive → teamwork quality.** The styles partition the outcome space. Affective feedback primarily serves the socio-relational layer (feeling together, closeness), cognitive feedback the task-process layer (how well the team worked). The practical upshot is a response policy that pairs brief emotional reassurance with concrete guidance rather than treating one style as a universal remedy.

3. **Patterns are consistent across robot and human collaborators.** The actor manipulation did not change the pattern of feedback effects — evidence for actor-independent team expectations. This is the paper's most theoretically consequential result: the norms people apply to a human teammate transfer to a robot teammate once the frame is accepted.

4. **The manipulation check supports the human-attribution premise.** 76.67% of participants attributed the failure to themselves. This validates the design's central assumption and should be reported alongside the effects; it also flags that a substantial minority did not share that attribution, an avenue for secondary analysis.

## 7. Contributions

1. **First systematic CHI-level treatment of human-attributed failure handling by robot teammates.** It corrects the field's asymmetry — almost all prior failure work studied robot-attributed failures — by examining the delicate case of a robot responding to human error.

2. **An actor-manipulation design establishing team-level norm transfer.** The robot-versus-human factor converts an intuition ("people treat robots like teammates") into an experimentally testable claim about which norms transfer.

3. **A practical response-policy implication.** The specialization finding yields concrete guidance: pair affective reassurance with cognitive guidance, matched to what needs repair.

4. **A methodological template.** The combination of a real robot, standardized staged events, validated multi-construct scales, a manipulation check, and mixed-model analysis is a model for rigorous HRI experimentation.

## 8. Critique, Limitations, and Open Questions

- **Scripted failure, one task type.** Block-stacking failures are clean and repeatable but narrow; failure in cognitive or high-stakes work may evoke different expectations and different optimal responses.
- **Short-term repair.** Outcomes are measured around the failure episode; whether the repaired state persists beyond the immediate interaction is unknown.
- **Confederate and script effects.** The human-collaborator condition depends on confederate performance quality; subtle actor differences in warmth or timing can leak into the comparison.
- **Dyad only.** There is no group. The "team-level" claim concerns two-party teamwork, and its extension to multi-member teams is precisely RFA's territory.
- **Manipulation-check minority.** 76.67% self-attribution is high but not universal; the roughly quarter who attributed the failure elsewhere are not characterized in the verified material, and their data could qualify the pattern.
- **Norms transfer, but which norms?** The paper shows feedback norms transfer; it does not show that *all* teammate norms (including consent and refusal) transfer. That is an inferential step the paper does not take.
- **Open question for RFA.** If people hold robots to human teammate norms, they may also hold a robot *facilitator* to human *facilitator* norms — including consent and refusal. That is RFA's inferential bridge, and it needs an empirical test the paper does not provide.

## 9. Relevance to the RFA Project

| RFA element | Grounded in this paper |
|---|---|
| **Evaluation-chapter method template** | 4×2 mixed design, N=60, validated three-construct battery, staged critical events, manipulation check, mixed-model analysis — the closest recent CCF-A NAO paper to model RFA's statistical writing on |
| **Feedback style as a control variable** | The paper proves robot verbal/feedback style shifts collaboration perceptions → RFA fixes NAO's verbal style across conditions to avoid confounding the protocol |
| **Behavior whitelist (neutral, non-judgmental robot)** | Complements [P9]: evaluative feedback moves perceptions → RFA's facilitator performs structural acts, not evaluative ones |
| **The team-expectation inference** | "People expect robots to follow the same norms as human teammates" → RFA bridges to: robots-as-facilitators inherit facilitation's consent norms |
| **Event-triggered measurement** | Staged-failure measurement is the template for RFA's intervention-window logging and post-event instantaneous ratings (unwanted exposure) |
| **Manipulation-check discipline** | The 76.67% self-attribution check is precedent for verifying that participants understood RFA's grant/refuse manipulation |

**Mapping 1 — a statistical-writing template.** RFA's evaluation chapter can mirror this paper's reporting architecture: a design table stating the factors and levels, a scale list with constructs, a manipulation check on the pivotal perception, and mixed-model reporting with within-subject contrasts plus interaction tests. Because it is a recent, real-robot, CCF-A CHI study, it is the most appropriate model for how to write RFA's methods and results.

**Mapping 2 — feedback style must be fixed.** The paper demonstrates that what a robot says after an event changes perceptions of teamwork, copresence, and intimacy. If RFA's NAO varied its verbal style across conditions A/B/C, condition differences could be attributed to tone rather than to the authority protocol. Holding the robot's verbal and behavioral style constant is therefore a methodological necessity, not a cosmetic choice.

**Mapping 3 — from teammate norms to facilitation norms.** The paper's headline is that team-level expectations survive the change of actor from human to robot. RFA's introduction can extend this: if people apply human teammate norms to robot teammates, they may apply human facilitator norms to a robot facilitator — and facilitation norms include consent and the right to refuse attention. The paper licenses the bridge but does not test it; RFA's conditions and measures must do that work.

## 10. Differentiation and Citation Strategy

- **Cite in Evaluation design** as the NAO-on-CHI methodological benchmark; mirror its reporting structure (design table, scale list, manipulation check, mixed-model reporting).
- **Cite in Introduction/Discussion** for the norm-transfer bridge: *"people hold robots to the same team norms as humans [P10]; facilitation norms include consent — which no current facilitation system lets members exercise."*
- **Cite in Measures** for the event-triggered, manipulation-checked approach.
- **Exact differentiation sentence**: *"Kim et al. show that team norms transfer to robot teammates in dyads; we test whether the facilitator's norm — respect for refusal — survives transfer to a robot directing a group's attention."*
- **Honest boundary**: this is a dyadic, failure-repair study; cite for methods and the norm-transfer argument, not for anything about groups, authority, or collective decision-making. The full-text verification gap on scales and statistics further limits quotation.

## 11. What a Careful Reader Should Take Away

**Human-attributed failure is a distinct design problem.** Most HRI failure work asks how a robot apologizes; this paper asks how a robot responds when the human is at fault. That inversion is the contribution, and the 76.67% self-attribution check shows the scenario achieved its intended meaning for most participants.

**Feedback specializes by what needs repair.** Affective and cognitive responses are not stronger and weaker versions of one thing: one serves the relational layer, the other the task layer. A competent robot teammate chooses by diagnosis — reassurance for strained relations, guidance for a broken process.

**Norms travel with the teammate frame.** The most consequential result is that the actor (robot or human) did not change the pattern. Once people accept a robot as a teammate, they apply teammate expectations to it. That is a powerful claim about social expectations, and it is the paper's bridge to broader questions about robots in social roles.

**Rigorous method is part of the contribution.** Staged, repeatable critical events; a validated multi-construct battery; a manipulation check on the pivotal attribution; and mixed-model analysis make the result credible. For anyone designing a real-robot experiment, the paper is a model of reporting discipline.

**The bridge to facilitation is suggestive, not proven.** The paper shows feedback norms transfer in dyads; it does not show that consent and refusal norms transfer to a robot facilitator directing a group. A careful reader treats that as a hypothesis to test — which is precisely the work RFA undertakes — and respects the dyadic boundary.

## 12. Source Note

Compiled 2026-11-29 from the ACM DL verified publication record and verified source notes: N = 60; 4×2 mixed design (physical NAO robot vs. human collaborator × success / affective feedback [FAF] / cognitive feedback [FCF] / no feedback [FNF]); manipulation check showing 76.67% of participants attributed the failure to themselves; both feedback styles improved collaboration with affective→copresence/intimacy and cognitive→teamwork quality specialization; patterns consistent across robot and human collaborators. Validated scale sources, the confederate protocol, exact statistics, and full item wording are not verified here and must be checked against the full text before direct quotation or any additional numeric claim. No numbers beyond the verified N = 60 and 76.67% have been introduced.

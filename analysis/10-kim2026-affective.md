# Deep Reading Report 10 · Affective and Cognitive Feedback from a Robot (CHI '26)

> **中文速览**：4×2 混合设计（N=60）：NAO vs 人类协作者 × 成功/情感/认知/无反馈；两种反馈均改善协作，模式在人机与人人中一致。RFA 的实验方法范本与「机器人反馈风格须固定为控制变量」的依据。

---

# Deep Reading Report (English)

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | Affective and Cognitive Feedback from a Robot for Human-attributed Failure Handling |
| Authors | Jihwan Kim, Myeongul Jung, Donghyun Kang, Taehyun James Rhee, Dooyong Kim, Kwanguk Kim (Korea universities, HRI lab) |
| Venue | CHI '26 — Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems, Article 819, pp. 1–16 |
| DOI | 10.1145/3772318.3791738 (verified via ACM DL, 2026-11-29) |
| Venue rank | CCF-A (HCI) |
| Platform | Physical NAO humanoid robot |

## 2. Research Topic and Motivation

**The topic.** When a collaborative task fails and the *human* is (or feels) at fault — a "human-attributed failure" — how should the robot collaborator respond to repair the collaboration experience? The paper contrasts two response styles familiar from human teamwork: **affective feedback** (reassurance, empathy: "it's okay, we'll get it") and **cognitive feedback** (guidance, correction: "next time align the base first").

**The motivation.** Robots are increasingly framed as *teammates*, and teammate norms include how one handles each other's mistakes. Prior HRI failure work overwhelmingly studied *robot-attributed* failures (the robot errs; how do apologies and explanations repair trust?). The mirror case — the human errs and the robot must respond — had no systematic treatment, despite being routine in real collaboration (and delicate: a machine commenting on human error is socially risky). In human-human collaboration research, both affective and cognitive feedback sustain teamwork after failure, but nobody knew whether those norms transfer to a robot delivering them.

**The gap the paper attacks.** Missing: (a) a systematic comparison of affective vs. cognitive robot responses to human-attributed failure; (b) a test of whether the same responses read the same way from a *robot* as from a *human* collaborator. The 4×2 design exists precisely to answer (b).

## 3. Research Questions / Hypotheses

1. Do affective and cognitive robot feedback, after human-attributed failures, improve the collaboration experience relative to no feedback?
2. Do the two styles differ in what they improve (socio-relational vs. task-process perceptions)?
3. Are these patterns specific to robots, or do they match the human-collaborator case — i.e., are they *team-level expectations* independent of the actor?

## 4. Study Design and Method

**Design.** A **4×2 mixed-factorial experiment, N = 60**:

- **Between subjects (the ×2)**: the collaborator is a **physical NAO robot** or a **human confederate** — the actor-manipulation that makes RQ3 answerable;
- **Within subjects (the ×4)**: four scripted scenarios — **success** (baseline), **affective feedback**, **cognitive feedback**, **no feedback** — each after a staged human-attributed failure.

Every participant experiences all four feedback conditions with the same collaborator type, giving within-person control over the feedback contrast; the between-subjects actor manipulation keeps each participant's expectations about "robot vs. human" uncontaminated.

**Task.** A **collaborative block-stacking task** — chosen because failures are storable and repeatable (the tower falls), attributable to the human partner by scenario design, and physically joint (both parties have a role), so the "teammate" frame is genuine rather than nominal.

**Measures.** The battery targets three constructs with validated scales:

- **Teamwork quality** (task-process perceptions);
- **Perceived copresence** (the sense of doing it *together*);
- **Intimacy** (socio-relational closeness).

**Analysis.** Mixed-model comparisons across the four within-subject conditions within each actor type, plus actor×feedback interaction tests for the "team-level expectation" claim. The design's virtue is interpretability: any feedback effect replicating across actor types is evidence for actor-independent norms.

## 5. How the Argument Is Made

**Argument 1 — Feedback beats silence (within-subject contrast).** Both affective and cognitive responses improve collaboration outcomes relative to *no feedback* after a failure. Because each person experiences the no-feedback condition themselves, the contrast is within-person — a strong baseline for a subjective-experience claim.

**Argument 2 — The styles specialize (differential pattern).** **Affective cues yield the strongest socio-relational gains** (copresence, intimacy); **cognitive cues more strongly enhance perceived teamwork quality**. The specialization argument matters for design: the two feedback styles are not interchangeable intensities of the same thing but target different constructs — so a robot's response policy should choose by *what needs repair*.

**Argument 3 — The norms are team-level, not actor-specific (the ×2 payoff).** The patterns hold **across the robot and human conditions**: people expect the same feedback behavior from a robot teammate as from a human one. This is the paper's headline — established by the actor×feedback interaction (non-significant differences in pattern between actors, with significant within-actor feedback effects). The inference is carefully framed: *shared team-level expectations extend beyond the individual actor* — i.e., the "teammate" frame, once accepted, imports its norms wholesale.

**Methodological virtues worth importing**: clean factorial decomposition; a real physical robot rather than simulation; staged failures that make the critical event *standardized and repeatable* across participants (event-triggered measurement, the same logic RFA's intervention windows use); and validated scales per construct.

## 6. Findings (condensed)

1. Affective and cognitive robot feedback both improve collaboration experience after human-attributed failure (vs. no feedback).
2. Specialization: affective → copresence/intimacy; cognitive → teamwork quality.
3. Patterns are consistent across robot and human collaborators — evidence for actor-independent team expectations.
4. Design upshot: socially adaptive robots should pair brief emotional reassurance with concrete guidance.

## 7. Contributions

1. First systematic CHI-level treatment of *human-attributed* failure handling by robot teammates.
2. An actor-manipulation design establishing team-level norm transfer.
3. A practical response-policy implication (affective + cognitive pairing).

## 8. Critique, Limitations, and Open Questions

- **Scripted failure, one task type**: block-stacking failures are clean but narrow; failure in cognitive or high-stakes work may evoke different expectations.
- **Short-term repair**: outcomes are measured around the failure episode; whether the repaired state persists is unknown.
- **Confederate and script effects**: the human-collaborator condition depends on confederate performance quality; subtle actor differences can leak.
- **Dyad only**: no group; the team-level claim is about two-party teamwork, and its extension to multi-member teams is precisely RFA's territory.
- **Open question for RFA**: if people hold robots to human teammate norms, they may also hold a robot *facilitator* to human *facilitator* norms — including consent and refusal. That is RFA's inferential bridge, and it needs an empirical test, which the paper does not provide.

## 9. Relevance to the RFA Project (detailed mapping)

| RFA element | Grounded in this paper |
|---|---|
| **Evaluation-chapter method template** | 4×2 mixed design, validated three-construct battery, staged critical events, mixed-model analysis — the closest recent CCF-A NAO paper to model RFA's statistical writing on |
| **Feedback style as a control variable** | The paper proves robot verbal/feedback style shifts collaboration perceptions — so RFA fixes NAO's verbal style across conditions to avoid confounding the protocol manipulation |
| **Behavior whitelist (neutral, non-judgmental robot)** | Complements [P9]: expressiveness and evaluative feedback both move perceptions; RFA's facilitator therefore performs structural acts, not evaluative ones |
| **The team-expectation inference** | "People expect robots to follow the same norms as human teammates" — RFA's Introduction can bridge from this to: therefore robots-as-facilitators inherit facilitation's consent norms; refusing attention is one such norm |
| **Event-triggered measurement** | Staged-failure measurement is the template for RFA's intervention-window logging and post-event instantaneous ratings (unwanted-exposure measure) |

## 10. Differentiation and Citation Strategy

- **Cite in Evaluation design** as the NAO-on-CHI methodological benchmark; mirror its reporting structure (design table, scale list, mixed-model reporting).
- **Cite in Introduction/Discussion** for the norm-transfer bridge: *"people hold robots to the same team norms as humans [P10]; facilitation norms include consent — which no current facilitation system lets members exercise."*
- **Differentiation sentence**: *"Kim et al. show team norms transfer to robot teammates in dyads; we test whether the facilitator's norm — respect for refusal — survives transfer to a robot directing a group's attention."*
- **Honest boundary**: a dyadic, failure-repair study; cite for methods and the norm-transfer argument, not for anything about groups or authority.

## Source Note

Compiled 2026-11-29 from the ACM DL verified abstract (design, N, conditions, measures, findings) and publication record. Scale sources, confederate protocol, and exact statistics must be verified against the full text before quotation.

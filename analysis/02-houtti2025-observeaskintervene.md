# Deep Reading Report 02 · Observe, Ask, Intervene (CHI '25)

> **中文速览**：9 场 ideation → virtual co-host 原型 → n=68 形成性实验；提炼 Observe-Ask-Intervene 框架；用户偏好「先问再干预」，但会合理化掉批评。RFA 与其授权门控同构，差异在于：RFA 把 ask 升级为可撤销/可否决的动态权利。

---

# Deep Reading Report (English)

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | Observe, Ask, Intervene: Designing AI Agents for More Inclusive Meetings |
| Authors | Mo Houtti, Moyan Zhou (University of Minnesota), Loren Terveen (University of Minnesota), Stevie Chancellor (University of Minnesota) |
| Venue | CHI '25 — Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems, Article 709, pp. 1–18 |
| DOI | 10.1145/3706598.3713838 (verified via ACM DL, 2026-11-29) |
| Venue rank | CCF-A (HCI) |
| Study scale | Formative lab study: n = 68 across 12 groups + 18 interviews |

## 2. Research Topic and Motivation

**The topic.** The paper studies how an AI agent — a "virtual co-host" — should intervene in video-conference meetings to make them more **inclusive**, i.e., to enable all attendees to participate to the extent they desire, while moderating negative meeting behaviors (domination, interruptions, exclusion).

**The motivation.** Inclusion in meetings matters (satisfaction, performance, creativity), but achieving it is hard work that normally falls on meeting leaders and human co-facilitators — roles that are expensive, unevenly trained, and unavailable at scale. The authors build on their own prior work showing that the burden of facilitation falls on VC meeting leaders who are often ill-equipped, and on a literature establishing that facilitation improves meeting outcomes. AI agents promise to scale facilitation — but *how* an agent should exercise that power is exactly the unsettled question.

**The gap the paper attacks.** Two research threads had developed separately: (a) meeting-support systems that intervene **automatically** (optimizing for efficiency: balance speaking time, cut monologues), and (b) CSCW work documenting that facilitation is a delicate social practice where *mis-timed or mis-aimed intervention damages the very dynamics it tries to fix*. Missing was a user-centered account of **when and how an agent should be allowed to act** — i.e., the *politics* of agent intervention, not just its effectiveness.

**The framing insight.** The authors adopt the metaphor of a **co-host**: not an autonomous director, but an assistant working alongside the host. This framing immediately raises design questions the automatic-intervention literature ignores: should the agent act on its own judgment? Should it check with someone first? With whom — the host, or the person about to be acted upon?

## 3. Research Questions

1. What intervention features do stakeholders (meeting leaders and participants) want an AI co-host to have?
2. How do participants experience and evaluate such an agent in actual group meetings — particularly when it intervenes on their behavior?
3. What design guidelines follow for AI agents that influence group behavior?

## 4. Study Design and Method

The paper uses a **three-stage, formative-then-evaluative design** — a pattern worth copying for RFA's own formative work.

**Stage 1 — User-centered ideation (9 sessions).** The authors ran nine ideation sessions to elicit desired co-host features from prospective users. The output is not just a feature list but a *normative model*: participants consistently wanted the agent to **observe** the meeting, **ask** before acting on a person, and only then **intervene**. This became the **OAI framework** — the paper's central conceptual contribution.

**Stage 2 — Prototype instantiation.** The insights were implemented in a "virtual co-host" prototype operating in video-conference settings: it monitors meeting behavior and can perform inclusive-facilitation actions (e.g., inviting a quiet participant to contribute, moderating dominating behavior), executing the OAI pattern.

**Stage 3 — Formative exploratory lab study (n = 68, 12 groups, 18 interviews).** Groups completed meeting tasks with the co-host present. Data sources are triangulated:

- **Behavioral/meeting outcomes** during sessions,
- **Post-session questionnaires** on experience and perceptions,
- **18 semi-structured interviews** probing reactions to specific interventions.

This combination lets the authors connect *what the agent did* to *how the target person made sense of it* — essential for a paper whose core findings are interpretive.

## 5. How the Argument Is Made

**Argument 1 — "Ask before intervening" is a requirement, not a nicety.** Evidence chain: (a) ideation participants *demanded* the ask step spontaneously; (b) in the lab study, users who experienced the OAI-style prototype **preferred it over fully autonomous intervention**; (c) interviews explain *why*: being intervened upon without consultation feels like being corrected in public by a machine, whereas asking preserves the target's agency. The claim is triangulated across preference data, comparative judgment, and explanatory interviews — this is what makes it convincing.

**Argument 2 — Even OAI has a failure mode: rationalization.** The most novel finding: participants **rationalized away** the co-host's critical feedback. When told (via the ask step) that they were dominating or interrupting, they constructed justifications for their behavior rather than adjusting it. The evidence is thematic: recurring rationalization patterns across interviews. The implication is deep — *permission to intervene does not guarantee acceptance of the intervention*. An agent can hold legitimate authority and still fail to change behavior.

**Argument 3 — Design guidelines.** From the two findings, the authors derive guidelines for agents that influence behavior and mediate group work, plus methodological guidance specific to mitigating inequitable participation. The guideline structure follows the CHI convention of grounding each guideline in a specific evidenced finding.

## 6. Findings (condensed)

1. Stakeholders converge on the **Observe–Ask–Intervene** pattern for agent facilitation.
2. The OAI prototype was preferred over fully autonomous intervention.
3. Users **rationalize away** critical feedback from the agent — acceptance of the intervention is a separate problem from permission to intervene.
4. Design and methodological guidelines for inclusive-meeting AI agents.

## 7. Contributions

1. The **OAI framework** — the field's clearest statement to date that agent intervention should be gated by a check with the affected person.
2. Empirical evidence (n=68) that users prefer gated over autonomous intervention.
3. Identification of the rationalization failure mode, with implications far beyond meetings.

## 8. Critique, Limitations, and Open Questions

- **Formative, not confirmatory**: the study is explicitly exploratory; no hypotheses are tested, effects are not quantified, and the sample is drawn from a specific institutional context.
- **Static permissions**: OAI operationalizes "asking" as a *per-incident* consultation designed at build time. There is no notion of the group *granting, limiting, revoking, or restoring* the agent's authority over time — the ask is a prompt, not a right.
- **No individual veto for third parties**: the ask goes to the person about to be acted upon; other members have no standing to block an intervention that harms someone else.
- **No embodiment, no gaze**: a virtual co-host has no physical attention to refuse — the "unwanted public exposure" dimension (being *looked at* and *named* by an embodied agent) is absent.
- **Open question**: does the ask itself become a burden when frequent? The paper gestures at intervention frequency as a tuning problem but leaves the cost side underexplored.

## 9. Relevance to the RFA Project (detailed mapping)

| RFA element | Relation to this paper |
|---|---|
| Permission gate (`PermissionChecker.decide()`) | OAI is the closest CCF-A antecedent: both gate agent action on a prior check. RFA cites OAI as the "static" baseline it extends. |
| Unanimous private grant (Condition B) | Operationalizes OAI's "ask" at the level of *authority*, not per-incident: the group asks once, persistently, about whether the robot may act at all. |
| Anonymous refusal + individual veto (Condition C) | Directly answers the paper's rationalization problem: instead of *persuading* the user to accept feedback, RFA gives users a **hard, private control** that the machine must obey — no acceptance required. |
| Revocable authority (challenge → pause → revoke) | OAI has no lifecycle for permission; RFA's contribution is precisely this lifecycle. |
| Coordination-cost hypothesis (H3) | The paper's silence on the cost side of asking motivates RFA's measurement of negotiation time. |
| Neutral robot behavior whitelist | The rationalization finding suggests critical-feedback interventions backfire; RFA's facilitator performs structural acts (inviting, summarizing), not judgmental ones. |

## 10. Differentiation and Citation Strategy

- **Cite in Related Work (Agent intervention & permission)** as the nearest prior work; the differentiation sentence is: *"Houtti et al. gate each intervention on a query to the affected participant — a design-time pattern. We make the *authority to intervene itself* a runtime, collectively negotiable resource: grantable, challengeable, revocable, and individually vetoed anonymously."*
- **Cite in Discussion** for the rationalization failure mode: RFA's refusal mechanism sidesteps acceptance because it is enforceable regardless of the target's persuadability.
- **Use it to justify Condition B**: B is "OAI, once, about everything" — making the A vs B vs C ladder a controlled decomposition of what OAI-style gating actually buys.
- **Honest boundary**: do not claim OAI "lacks" refusal — it was never its question. Frame as complementary: they solve *how to ask*; we solve *who holds the power*.

## Source Note

Compiled 2026-11-29 from the ACM DL verified abstract (which details the 9 ideation sessions, prototype, n=68/12 groups/18 interviews, OAI framework, preference result, and rationalization finding), plus publication-history metadata. Interview themes and guideline wording must be verified against the full text before direct quotation.

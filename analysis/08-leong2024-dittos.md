# Deep Reading Report 08 · Dittos (CSCW '24)

> **中文速览**：焦点小组（n=24）+ WoZ（10 组，n=39）对比 Ditto（形似本人）vs Delegate（不形似）；Ditto 更能唤起在场感与信任；暴露礼仪、声誉、问责风险。RFA 用它论证「权威来自委托且伴随问责 → 授权必须可撤回」。

---

# Deep Reading Report (English)

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | Dittos: Personalized, Embodied Agents That Participate in Meetings When You Are Unavailable |
| Authors | Joanne Leong, John Tang, Edward Cutrell, Sasa Junuzovic, Gregory Paul Baribault, Kori Inkpen (Microsoft Research) |
| Venue | CSCW '24 — Proceedings of the ACM on Human-Computer Interaction, Vol. 8, Issue CSCW2, Article 494, pp. 1–28 |
| DOI | 10.1145/3687033 (verified via ACM DL, 2026-11-29) |
| Venue rank | CCF-A (CSCW, PACM HCI) |
| Study scale | 6 focus groups (n=24) + Wizard-of-Oz study (10 groups, n=39), recruited within a large technology company |

## 2. Research Topic and Motivation

**The topic.** Meetings routinely happen when someone indispensable cannot attend. The paper explores a radical remedy: send a **Ditto** — a personalized embodied agent that *visually resembles* you, *sounds like* you, *possesses knowledge about you*, and can participate in the meeting on your behalf. How do coworkers experience such an agent, and what does it do to meeting dynamics?

**The motivation.** Absence is a structural problem in hybrid organizations: decisions get made without key stakeholders, then re-litigated. Existing proxies are weak (a colleague relaying notes; a recording watched later). Telepresence avatars exist but are generic. The authors push the personalization frontier: if the agent is *recognized as you* by the group, perhaps presence, trust, and decision influence can be partially preserved.

**The gap the paper attacks.** Prior work on meeting agents studied *functional* delegation (an assistant bot that takes notes or answers questions) or *appearance* (avatars in telepresence) — but not the **personalized-identity** configuration where the agent's social power derives from *being taken for a specific absent person*. That configuration raises novel CSCW questions — representation, accountability, social etiquette — that generic agents do not.

## 3. Research Questions / Aims

1. In which meeting contexts is sending a personalized embodied agent appropriate, and what concerns arise? (focus groups)
2. How does a Ditto perform in real meetings compared with a non-personalized Delegate — in presence, trust, and decision-making? (WoZ study)
3. What relational dynamics (etiquette, reputation, accountability) does personalized delegation create?

## 4. Study Design and Method

**Stage 1 — Focus groups (6 groups, n=24).** Employees at a large technology company discussed scenarios in which a Ditto might represent them. The focus-group format is chosen deliberately: *social acceptability* judgments are formed and contested in groups, and the method surfaces shared norms (and disagreements) that one-on-one interviews miss. Outputs: appropriate contexts; social-acceptability concerns; representation risk; and feedback on **visual design characteristics** of Dittos.

**Stage 2 — Wizard-of-Oz study (10 groups, n=39).** Teams held real meetings with two counterbalanced agent configurations:

- **Ditto**: the embodied agent resembling the absent person (visually and vocally personalized, knowledgeable about them);
- **Delegate**: an equivalent agent *without* personal resemblance — the crucial **control condition**, isolating the effect of *personalized identity* from mere *embodied agent presence*.

A WoZ regime is appropriate and honest at this technical moment: full real-time personalization (visual likeness + voice + knowledge grounding) was not reliably automatable, so a human operator drove the agent under script. The WoZ disclosure/debrief protocol is the standard safeguard. Meetings were actual work meetings with real stakes, recruited internally — maximizing ecological validity within a corporate boundary.

**Measures and data.** Meeting observations; post-meeting questionnaires assessing perceived **presence and trust** and decision impacts; interviews probing relational dynamics. The two-condition design supports comparative claims (Ditto vs. Delegate) while focus-group + interview material carries the interpretive findings (etiquette, reputation, accountability).

## 5. How the Argument Is Made

**Argument 1 — Personalized identity changes the agent's social weight.** The Ditto-vs-Delegate contrast is the paper's experimental core: findings that Dittos (vs. Delegates) evoke stronger **feelings of presence and trust** and **inform decision making** attribute those effects to *personalized identity*, not to embodiment per se. This is a clean controlled-comparison argument — the same meeting, the same agent capability, only the identity link varies.

**Argument 2 — With identity comes liability (the finding RFA builds on).** Focus groups and interviews surface the relational costs: maintaining **social etiquette** on the principal's behalf; managing the principal's **professional reputation** (the agent's phrasing is *the person's* phrasing in the room); and **accountability** — when the agent errs or oversteps, who answers: the operator, the principal, the designer? The argumentative structure is a *rights-liability symmetry*: the same identity link that creates trust also creates exposure. Delegation is powerful *because* it binds the principal — and that binding is exactly why it must be controllable and reversible.

**Argument 3 — Context-dependence is the deployment constraint.** The focus groups' central deliverable — *which meetings are appropriate* — establishes that personalized delegation is not a global setting but a **context-governed practice**: high-stakes negotiations, sensitive personnel topics, and symbolic meetings were judged unfit. This grounds the paper's design recommendations in members' own normative boundaries.

## 6. Findings (condensed)

1. Appropriate-context map for Ditto deployment, with clear unfit categories.
2. Dittos (vs. Delegates) evoke presence and trust and influence decision making.
3. Personalized delegation creates etiquette, reputation, and accountability risks that generic agents do not.
4. Visual/personalization design characteristics that read as "them" without entering uncanny territory.

## 7. Contributions

1. The first CSCW-scale empirical account of *personalized-identity* meeting agents.
2. A two-condition evidence base separating identity effects from embodiment effects.
3. A normative agenda (etiquette, reputation, accountability) for delegation systems.

## 8. Critique, Limitations, and Open Questions

- **WoZ confessions**: agent fluency was operator-backed; autonomy realism awaits the technology. Disclosed, but limits generalization to deployed systems.
- **One corporate culture**: norms of representation and accountability inside a large tech firm may travel poorly to other organizational cultures.
- **Delegation is one-shot and principal-owned**: the study treats delegation as a *per-meeting decision made by the absent principal*. There is no model of the group's standing to contest the agent, no revocation mid-meeting, and no collective authorization — the principal's authority is assumed, never negotiated.
- **Open question for RFA**: Dittos establish that *a principal* delegates an agent; RFA asks what happens when the *delegated party is the whole group* — and whether members can revoke what the group granted.

## 9. Relevance to the RFA Project (detailed mapping)

| RFA element | Grounded in this paper |
|---|---|
| The theoretical chain "authority derives from delegation → delegation must be revocable" | The rights-liability symmetry finding: identity-based trust creates identity-based exposure |
| Condition C's revoke/restore lifecycle | The paper documents the *cost* of uncontrolled delegation; RFA supplies the control mechanism |
| Group-level (not principal-level) authorization as a novel move | Dittos' principal-owned delegation is the contrast case |
| Accountability framing for robot facilitation | Facilitator interventions are attributable acts; the group needs a standing answer to "who answers for the robot?" |
| Neutral-agent presentation ( Delegate as a baseline condition) | Methodological precedent for manipulating *identity/authority attributions* while holding capability constant — exactly RFA's B vs. C logic |

## 10. Differentiation and Citation Strategy

- **Cite in Related Work (delegation & authority)** and in the justification of revocability: *"Dittos demonstrate that embodied delegation creates accountability and reputation risks for the delegating party [P8]; we extend delegation from a single principal to the collective, and make it continuously revocable rather than per-meeting."*
- **Cite in Discussion** when interpreting challenge/revoke events: revocation is the group's answer to the accountability question the paper raises.
- **Methodological citation**: the Ditto/Delegate design legitimizes RFA's approach of manipulating *authority attributions* while holding robot capability fixed.
- **Honest boundary**: Dittos is about *representing an absent person*; do not overstretch to facilitation authority — the citation should credit the delegation frame, then locate RFA's move (collective grant + revocability) as the delta.

## Source Note

Compiled 2026-11-29 from the ACM DL verified abstract (stage sizes, Ditto/Delegate contrast, presence/trust/decision findings, etiquette/reputation/accountability findings). Interview themes and questionnaire instruments must be verified against the full text before direct quotation.

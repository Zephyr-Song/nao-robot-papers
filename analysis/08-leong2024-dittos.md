# Deep Reading Report 08 · Dittos (CSCW '24)

> **中文速览**：焦点小组（n=24）与 Wizard-of-Oz 研究（10 组，n=39）对比「形似本人的 Ditto」与「不形似的 Delegate」；Ditto 更能唤起在场感与信任，却也带来礼仪、声誉与问责风险，用户甚至倾向于宽容 AI 幻觉、不愿与 AI 争论。RFA 借此论证：权威源于委托且伴随问责，因此授权必须可撤回、可挑战。

---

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

**The topic.** Meetings routinely happen when someone indispensable cannot attend. Decisions are made and then re-litigated by the absent stakeholder. The paper explores a radical remedy: send a **Ditto** — a personalized embodied agent that visually resembles you, sounds like you, possesses knowledge about you, and participates in the meeting on your behalf. The question is not whether the technology is feasible in the abstract but how coworkers *experience* such an agent and what it does to the meeting's social fabric.

**The motivation.** Absence is a structural problem in hybrid organizations. Existing proxies are weak: a colleague relays notes, a recording is watched later, and the absent perspective is reconstructed rather than voiced. Telepresence avatars are generic — they carry a feed, not the identity of a specific person. The authors push the personalization frontier: if the agent is *recognized as you*, perhaps presence, trust, and decision influence can be partially preserved across the absence. This is a claim about the social function of identity, not graphic novelty.

**The gap.** Prior work studied either *functional* delegation (a bot that takes notes or answers questions) or *appearance* (generic avatars). Missing is the **personalized-identity** configuration, in which the agent's social power derives precisely from *being taken for a specific absent person*. That configuration raises questions generic agents do not: Who is responsible for what the agent says? Does it have the right to disclose personal positions? What etiquette governs an agent that stands in for a person but is not that person? These are CSCW questions about representation and normative order, and they are the paper's real subject.

**Why it matters now.** The work sits at a moment when generative AI made voice-cloned, visually embodied agents plausible. Yet the authors treat the Ditto as a *social object* before a technical one: the interesting problems are not "can we render a likeness" but "what happens to a group when a likeness speaks with someone's authority." That reframing is why the paper reaches beyond meeting assistants — and why it serves as a foundation for thinking about delegated authority in robot-mediated groups.

## 3. Research Questions

1. **In which meeting contexts is sending a Ditto appropriate, and what concerns arise?** Exploratory and normative. Unpacked: which categories of meeting (routine updates, high-stakes negotiation, sensitive personnel topics, symbolic ceremonies) do participants deem suitable or unfit, and why? The focus-group method is chosen because appropriateness norms are socially negotiated.

2. **How does a Ditto perform in real meetings compared with a Delegate — in presence, trust, and decision-making?** The causal/comparative question. The Delegate is the control: identical capability and meeting, only the *identity link* varies, so any difference is attributable to personalized identity. "Performance" is operationalized as perceptual (felt presence, trust) and consequential (influence on decisions).

3. **What relational dynamics — etiquette, reputation, accountability — does personalized delegation create?** The interpretive question. Unpacked: What obligations does the group feel toward the agent? How does the agent's conduct reflect on the principal? Who answers when it errs? It also surfaces subtler themes — discounting AI statements as hallucination, reluctance to argue with the agent, and the reputational anxiety of the Marie Antoinette anecdote.

## 4. Study Design and Method

**Architecture.** A two-stage mixed-methods design: formative focus groups, then a controlled field study. The first generates the normative map and design requirements; the second tests the core social-psychological claim with reasonable ecological validity.

**Stage 1 — Focus groups (6 groups, n=24).** Employees at a large technology company discussed scenarios in which a Ditto might represent them. The format is deliberate: acceptability judgments are formed and contested in groups, surfacing shared norms *and* disagreements that interviews miss. Outputs were a map of appropriate/inappropriate meeting contexts, a catalogue of social-acceptability concerns, and feedback on visual characteristics that read as "them" without entering uncanny-valley territory.

**Stage 2 — Wizard-of-Oz study (10 groups, n=39).** Teams held real work meetings with two counterbalanced configurations:

- **Ditto**: an embodied agent resembling the absent person — visually and vocally personalized, knowledgeable about them.
- **Delegate**: an equivalent agent *without* personal resemblance — the crucial control isolating *personalized identity* from mere *embodied presence*.

Counterbalancing order guards against sequence effects; internal recruitment and real meetings maximize ecological validity within the corporate boundary.

**Why Wizard-of-Oz is honest.** Full real-time personalization — simultaneous likeness, voice cloning, and knowledge grounding — was not reliably automatable, so a human operator drove the agent under script. The authors disclose this and use the standard debrief. The trade-off is explicit: WoZ buys control and realism of *social situation* while forgoing claims about autonomous behavior. The paper never claims autonomy; it claims something about how people *respond to a personalized identity* when credibly performed.

**The "sanctioned reason" mechanism.** A notable discussion observation is that groups looked for a **sanctioned reason** — a justification they could accept as legitimately flowing from the principal — before granting an utterance full authority. When available, the identity link held; when not, acceptance became fragile. Delegation is thus not a binary switch but an *ongoing interpretive achievement*: the group continuously asks whether the agent's speech is properly authorized.

**Hallucination discounting and reluctance to argue.** Participants sometimes **discounted the agent's statements as AI hallucination**, attributing errors to "the AI" rather than the principal — this protects the principal but hollows out the point of a personalized representative, since listeners can write off the Ditto as "just the model." Separately, participants were **reluctant to argue with the agent** even when they disagreed: arguing with a machine feels awkward or futile. This asymmetry — the agent speaks with human authority, but humans cannot comfortably contest it — is a governance problem inside a usability observation.

**The Marie Antoinette anecdote.** The discussion imagines a Ditto producing a tone-deaf, out-of-touch statement on its principal's behalf — a "let them eat cake" moment. It is not a quirky aside but a compact illustration of reputation risk: a personalized agent can make its principal appear arrogant precisely because it speaks *as them*, turning the agent's poor judgment into the principal's liability.

**Measures.** Meeting observations; post-meeting questionnaires on perceived **presence and trust** and decision impacts; interviews on relational dynamics. The two-condition design supports the comparative claim, while focus-group and interview material carries the interpretive findings.

**Analytical stance.** Qualitative-dominant with a controlled comparison layered on top: questionnaire differences evidence the identity effect; interview themes evidence the normative consequences. Appropriate for CSCW, this means the causal claim rests on the strength of the Ditto/Delegate contrast rather than elaborate modeling.

## 5. How the Argument Is Made

**Argument 1 — Personalized identity changes the agent's social weight.** The Ditto-vs-Delegate contrast is the experimental core. Stronger presence, trust, and decision influence attributed to Dittos are credited to *personalized identity*, not embodiment per se: same meeting, same capability, only the identity link varies. The warrant is the experimental control — with everything else held constant, the identity link is the most plausible explanation.

**Argument 2 — With identity comes liability.** Focus groups and interviews surface the costs: maintaining **social etiquette** on the principal's behalf; managing **professional reputation** (the agent's phrasing is *the person's* phrasing); and **accountability** — when the agent errs, who answers: operator, principal, designer? The Marie Antoinette anecdote dramatizes the reputation risk, hallucination discounting shows defensive coping, and reluctance to argue shows eroded contestability. The structure is a *rights–liability symmetry*: the link creating trust also creates exposure. Delegation is powerful *because* it binds the principal — which is exactly why it must be controllable and reversible.

**Argument 3 — Authorization is a continuous interpretive process.** The sanctioned-reason finding reframes delegation from a one-time transfer into an ongoing negotiation. Authority is not a property the agent possesses but a relationship the group grants or withholds moment by moment. It is a short conceptual step to the idea that authority must therefore be *revocable*.

**Argument 4 — Context-dependence is the deployment constraint.** The focus groups' central deliverable — *which meetings are appropriate* — establishes personalized delegation as a **context-governed practice**. High-stakes negotiation, sensitive personnel topics, and symbolic meetings were judged unfit. This grounds design recommendations in members' own normative boundaries rather than researcher-imposed rules.

## 6. Findings

1. **A context map with clear unfit categories.** Routine, low-stakes informational meetings were seen as reasonable for a Ditto; high-stakes negotiation, sensitive personnel matters, and ceremonial meetings were judged inappropriate. These are settings where the principal's *embodied presence* carries meaning that cannot be substituted — where "being there" is itself the point. The group, not the technology, defines where delegation is legitimate.

2. **Dittos evoke presence and trust and influence decisions.** The controlled comparison supports the claim that personalized identity — not mere embodiment — produces the effect: stronger sense of the absent person's presence, more trust, and reported decision influence. The result validates the intuition that a representative which looks and sounds like the principal carries social weight a generic agent does not.

3. **Personalized delegation creates etiquette, reputation, and accountability risks.** These emerged consistently. Etiquette: obligations toward the agent resembling those toward the person. Reputation: the agent's tone reflects on the principal, with the Marie Antoinette anecdote as cautionary case. Accountability: when the agent missteps, responsibility is diffuse. The trust dividend and liability exposure are the same coin.

4. **Groups seek sanctioned reasons, discount hallucination, and avoid arguing.** The search for a sanctioned reason shows authority is continuously evaluated. Hallucination discounting protects the principal but drains the agent's authority; reluctance to argue shows the group lacks a comfortable channel to contest it. Together they describe a relationship in which the agent acts with human-like authority while the group's capacity to push back atrophies — the condition that makes explicit contestability mechanisms necessary.

## 7. Contributions

1. **The first CSCW-scale empirical account of personalized-identity meeting agents.** It names and studies a configuration previously discussed in speculative futures, converting an intuitive idea into a documented phenomenon with a map of contexts, effects, and risks.

2. **A two-condition evidence base separating identity from embodiment.** Ditto/Delegate gives the field a controlled way to ask "is it the person or just the robot?" — reusable for any study of attributed authority.

3. **A normative agenda for delegation systems.** Etiquette, reputation, and accountability join usability metrics, enriched by mechanisms — sanctioned reason, hallucination discounting, reluctance to argue — that explain why delegation is fragile.

4. **A design-oriented boundary map.** By identifying inappropriate meetings, the paper grounds guidance in user norms rather than engineering convenience.

## 8. Critique, Limitations, and Open Questions

- **Wizard-of-Oz confessions.** Fluency was operator-backed; autonomy realism awaits the technology. Disclosed honestly, but it limits generalization to deployed systems — hallucination discounting may change when errors come from a real model.
- **One corporate culture.** Norms of representation and accountability inside a large tech firm may travel poorly across organizations, hierarchies, or cultures; the context map is locally before globally valid.
- **Novelty effects.** Deference and reluctance to argue may be artifacts of unfamiliarity that attenuate with repeated exposure; the design cannot disentangle novelty from durable response.
- **Delegation is one-shot and principal-owned.** There is no model of the group's standing to contest, no mid-meeting revocation, no collective authorization — the principal's authority is assumed, never negotiated. This gap is the present project's target.
- **Authority is described but not engineered.** The paper shows authorization is continuous and contestability weak but supplies no mechanism for granting, challenging, or withdrawing authority. It diagnoses the need without the intervention.
- **Attribution of accountability is unresolved.** It documents diffuse responsibility but does not apportion who *should* answer; the symmetry is asserted more cleanly than empirically distributed.
- **Open question for RFA.** Dittos shows *a principal* delegating; the present project asks what happens when the *delegated party is the group* — and whether members can revoke what they collectively granted. The reluctance-to-argue finding makes this urgent: without an explicit refusal channel, contestation is behaviorally suppressed.

## 9. Relevance to the RFA Project

| RFA element | Grounded in this paper |
|---|---|
| "Authority derives from delegation → must be revocable" | Rights–liability symmetry: identity-based trust creates identity-based exposure |
| Group-level (not principal-level) authorization | Dittos' principal-owned, one-shot delegation is the contrast case |
| Contestability and anonymous refusal | Reluctance to argue motivates a sanctioned, low-cost channel to withhold attention |
| Sanctioned-reason lens on robot acts | Authorization is continuous → RFA's gate checks it at each intervention |
| Condition C's revoke/restore lifecycle | The paper documents the *cost* of uncontrolled delegation; RFA supplies control |
| Accountability framing for facilitation | Interventions are attributable acts; the group needs an answer to "who answers?" |
| Neutral-agent presentation (Delegate baseline) | Precedent for manipulating *authority attributions* while holding capability constant |
| Hallucination discounting | Warns listeners may attribute robot acts to "the system," diffusing authority |

**Mapping 1 — from symmetry to revocability.** The deepest lesson is that the mechanism creating trust is inseparable from the one creating liability. A robot facilitator granted authority to direct attention becomes an agent whose acts are attributable to the group that empowered it. If those acts exclude or misrepresent members, the group needs a standing way to withdraw the grant. RFA's ACTIVE/PAUSED/REVOKED states are an engineering answer to the liability half of the symmetry.

**Mapping 2 — from reluctance to argue to anonymous refusal.** The reluctance finding is a design requirement. A facilitator calling on people by name creates the same deference: members may comply with unwanted attention rather than contest it. RFA's anonymous refusal gives an identity-safe way to withhold attention — changing the cost of contest from socially awkward to structurally supported, directly serving H1 (freedom to refuse) and H2 (unwanted exposure).

**Mapping 3 — from sanctioned reason to the gate.** Sanctioned reason says authority is granted moment by moment, contingent on a legible justification. RFA's `PermissionChecker.decide()` operationalizes this: each intervention consults the current state and deny reason before acting. The paper supplies the theory; RFA supplies the architecture.

## 10. Differentiation and Citation Strategy

- **Cite in Related Work (delegation & authority)** and revocability justification: *"Dittos demonstrate that embodied delegation creates accountability and reputation risks for the delegating party [P8]; we extend delegation from a single principal to the collective, and make it continuously revocable rather than per-meeting."*
- **Cite in the Introduction** for the contestability gap: reluctance to argue motivates why an explicit refusal channel is needed.
- **Cite in Discussion** for challenge/revoke events: revocation is the group's answer to the accountability question.
- **Methodological citation**: Ditto/Delegate legitimizes manipulating *authority attributions* while holding capability fixed — conditions B vs. C.
- **Exact differentiation sentence**: *"Where Dittos studies how one absent principal authorizes an agent to speak for them, we study how a present group collectively grants, challenges, and revokes a robot's authority to direct attention — and we add the refusal channel that Dittos' participants found missing."*
- **Honest boundary**: Dittos concerns *representing an absent person*, not facilitation in a co-present group; credit the delegation frame, then locate RFA's move (collective grant + revocability + anonymous refusal) as the delta. Single-company, novelty, and WoZ limits caution against universality.

## 11. What a Careful Reader Should Take Away

**Identity is a social technology.** The Ditto is powerful not because it renders a face but because the group *takes it as* the absent person; the measured effects are effects of attribution, not graphics. For delegated-agent design, the group's interpretive frame is the real interface.

**Trust and liability are the same variable.** The rights–liability symmetry is the most transferable insight: anything that makes an agent speak with authority makes its speech attributable to the principal. Designs optimizing trust without engineering accountability are incomplete — the conceptual bridge to revocable authority.

**Contestability can silently erode.** Hallucination discounting and reluctance to argue show two failure modes: the group dismisses the agent (draining authority) or defers to it (suppressing its own voice). Healthy delegation keeps both the agent's authority and the group's voice legible and exercisable.

**Delegation is a process, not a switch.** Sanctioned reason reframes authorization as ongoing, with the design consequence that authority must be checked at each action, not assumed once — the logic behind a per-intervention gate.

**Boundaries matter as much as findings.** Single company, novelty, and WoZ define the claim's outer edge: the paper shows what happens when a personalized identity is credibly performed in one culture, not what any deployed system will do. Carry the effects forward as hypotheses, not laws.

## 12. Source Note

Compiled 2026-11-29 from the ACM DL verified publication record and discussion/limitations material: stage sizes (6 focus groups / n=24; WoZ 10 groups / n=39), the Ditto-versus-Delegate contrast, presence/trust/decision findings, etiquette/reputation/accountability themes, and the specific discussion items — sanctioned reason, AI hallucination discounting, the Marie Antoinette anecdote, reluctance to argue, and the stated limitations (single company, novelty, Wizard-of-Oz). Exact wording of anecdotes, interview themes, instruments, and statistics should be verified against the full text before direct quotation. No specific numbers beyond those listed above have been introduced.

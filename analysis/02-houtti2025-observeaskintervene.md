# Deep Reading Report 02 · Observe, Ask, Intervene (CHI '25)

> **中文速览**：9 场 ideation → 规则式 virtual co-host 原型 → 形成性实验（n=68、12 组、18 访谈）。用户自发要求「先问再干预」，提炼为 Observe–Ask–Intervene（OAI）框架；但参与者会把机器人的批评合理化掉，且议题满意度提升来自「在场」而非干预本身。RFA 与 OAI 的授权门控同构，差异在于把 per-incident 的 ask 升级为可授予、可挑战、可撤销、可否决的动态权利。

---

# Deep Reading Report (English)

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | Observe, Ask, Intervene: Designing AI Agents for More Inclusive Meetings |
| Authors | Mo Houtti, Moyan Zhou, Loren Terveen, Stevie Chancellor (University of Minnesota) |
| Venue | CHI '25, Yokohama (ACM manuscript version: 29 pages) |
| DOI | 10.1145/3706598.3713838 (verified via ACM DL, 2026-11-29) |
| Venue rank | CCF-A (HCI) |
| Study scale | 9 ideation sessions; rule-based Discord prototype; formative between-subjects lab study, n = 68 across 12 groups of 4–7, plus 18 interviews |
| Materials | Full paper text available locally (02.txt); all figures below are from it |

## 2. Research Topic and Motivation

**The topic.** The paper asks how an AI agent — framed as a "virtual co-host" — should intervene in video-conference meetings to make them more **inclusive**, defined as enabling all attendees to participate to the extent they desire. The agent is meant to moderate negative behaviors (domination, interruptions, exclusion) and support the human host, not replace them.

**Motivation.** Inclusion improves satisfaction, performance, and creativity, but facilitation is hard work that normally falls on meeting leaders and human co-facilitators — roles that are expensive, unevenly trained, and unavailable at scale. The authors' own prior interview work [42] found that VC meeting leaders bear the facilitation burden while lacking both training and technical affordances to delegate it. AI promises to scale facilitation, but *how* an agent should exercise that power is the unsettled question.

**The gap.** Two literatures had developed apart. Meeting-support systems intervene **automatically**, optimizing efficiency by balancing speaking time and cutting monologues; CSCW work shows facilitation is a delicate social practice in which mistimed or mis-aimed intervention damages the very dynamics it tries to fix. Missing was a user-centered account of *when and how an agent should be allowed to act* — the politics of intervention, not just its effectiveness. The co-host metaphor immediately surfaces questions the automatic-intervention literature ignores: should the agent act on its own judgment? Check with whom — the host, or the person about to be acted upon?

**Framing.** The authors explicitly position OAI against prior human-AI guidance: Amershi et al.'s guidelines [6], Schmidt's argument that determining what happens is a basis for feeling safe [73], Schmidt and Herrmann's intervention user interfaces [74], and Lai et al.'s conditional delegation [53]. The paper is thus an empirical test of the claim that agency-preserving interactivity improves acceptability, conducted in a synchronous group setting rather than a single-user one.

## 3. Research Questions

1. What intervention features do stakeholders want an AI co-host to have? Answered through nine ideation sessions with employed VC users.
2. How do participants experience and evaluate the agent in actual group meetings, especially when it intervenes on their behavior? Answered through the formative lab study and interviews.
3. What design and methodological guidelines follow for agents that influence group behavior? Derived by connecting the two empirical stages to prior human-AI and groups literature.

## 4. Study Design and Method

**Stage 1 — ideation.** Nine sessions over Zoom with employed VC users (demographics in the paper's Table 1, D1–D9), compensated $20, IRB-approved, recorded and transcribed. Each session began with the co-host metaphor and a constraint: the agent could act like a participant via text, audio, or platform affordances but could not modify the VC UI. The session then had a ~30-minute design activity and a ~15-minute Jamboard sketch-and-presentation. Two authors ran sessions and analyzed artifacts using collaborative design thinking, deriving final features from participant ideas.

**Design insights.** Participants spontaneously demanded interactivity and privacy. D6 proposed a "trigger, message, call to action" cycle; the authors renamed it **Observe, Ask, Intervene**. D6 also wanted speaking-time visualizations shown only to the facilitator or the over-participator, predicting that public display would make over-participators "anxious, and counting the seconds as they're speaking." D2 and D6 suggested speaking time as the baseline metric; D2 warned public display could also embarrass under-participators.

**Stage 2 — system.** A rule-based Discord bot implemented in Discord.py, using Selenium and custom JavaScript to monitor speaking time at 1-second intervals in Discord's browser interface, with R/ggplot2 visualizations sent as direct messages. The authors deliberately withheld technical details (a Wizard-of-Oz-like choice) to study reactions to a robust system.

**Observe.** The bot introduced itself and said it would "observe conversational dynamics," deliberately leaving the phrase vague to test for a "watching-eye" effect [44]. Triggers were over-inclusive so Observe would not bottleneck the study: (1) after 8 minutes, a non-host spoke more than twice or less than half the average; or (2) half the meeting time elapsed — guaranteeing an Ask by minute 15 of the 30-minute meeting.

**Ask.** Anyone below average speaking time was treated as an under-participator and asked three yes/no questions: (1) "Have you felt able to express yourself, put forward your own ideas, and contradict others when necessary?"; (2) "Have you felt inhibited from participating… because of the behavior of other meeting members (other than the host)?"; (3) an optional free-form message to pass anonymously to the host. Questions 1 and 2 were adapted from Davison's revalidated meeting assessment instrument [25]. "No" on Q1 activated the host intervention; "yes" on Q2 activated host and over-participator interventions. The bot was easy to ignore — no reply meant no action — and gave no detail about how it would intervene.

**Intervene.** The host received a private message with suggestions and a bar chart of every member's speaking time; under-participators were made most visible by placing them at the top and scaling name size inversely with speaking time, while the host's own time was excluded so as not to discourage facilitation. Over-participators (the top speaker; a >2× average rule never triggered) received their time relative to other non-hosts. Targets got updated visualizations every 4 minutes; messages were queued until the receiver's microphone had been inactive for at least 5 seconds.

**Stage 3 — lab study.** Between-subjects design; 68 students across 12 sessions of 4–7, mostly knowing some but not all others. Five control sessions (n = 28) and five treatment sessions (n = 29) began; because natural interventions triggered only twice (one correct, one input error), researchers manually triggered interventions in two further treatment groups (n = 11), bringing treatment to n = 40. Each session: icebreaker; 10-minute solo "Lost at Sea" ranking of 15 items [13]; 30-minute group meeting with a randomly selected host; Qualtrics post-study questionnaire using Davison's five constructs (Communication, Discussion Quality, Status Effects, Teamwork, Efficiency — the survey omitted items E1/E4, so Efficiency was dropped from the main table); and ~13-minute semi-structured interviews with 18 participants (10 under-participators, 3 over-participators, 5 hosts).

**Analysis.** Inductive thematic analysis (open, axial, selective coding) of interviews, supplemented by Welch's two-sample t-tests on questionnaire responses. The explicit aim was formative: understand whether each OAI premise was acceptable and effective, not to test preregistered hypotheses.

## 5. How the Argument Is Made

**Claim 1 — "Ask before intervening" is a requirement, not a nicety.** Evidence chain: ideation participants demanded the step spontaneously; in the lab, almost every under-participator preferred the asking co-host over autonomous intervention *even after bearing the burden of answering*; interviews explain why — being corrected in public by a machine feels different from being consulted. The triangulation across design sessions, preference judgments, and explanatory interviews is what makes the claim convincing. Notably, when asked to assume perfect inference, participants still preferred asking: U8 said "I like retaining agency, so I would still prefer it to ask questions than try to analyze my face."

**Claim 2 — Asking fixes an accuracy problem that cannot be engineered away.** Participants worried AI would misread their state and act on a false inference ("it might be wrong, and then it negatively impacts the person," U2). Asking substitutes the participant's subjective experience for an algorithmic proxy. The warrant is that subjective inclusion is *more reliable* than facial or vocal inference — a claim the authors borrow from prior human-AI work rather than test directly.

**Claim 3 — Even OAI has a failure mode: rationalization.** The most novel finding. Participants who received critical feedback constructed self-serving justifications rather than changing behavior. H1 said inclusive leadership "wasn't a huge change for me"; H4, who spoke 68.7% of a 13-minute meeting against a median of 28 minutes, insisted "I didn't feel that anybody was hogging the talking time"; O1 conceded "I'm talking, but I'm also conceding some of my opinions," while U5 described the same meeting as "very rapid-fire." The authors explain this through cognitive dissonance [37], self-serving bias [80], and above all the low normative pressure AI exerts, citing Vollmer et al. [86].

**Claim 4 — The placebo effect Separates perception from behavior.** Treatment groups rated meetings better on Communication (8.45 vs 6.18, p = .005) and Status Effects (7.83 vs 6.05, p = .04), but Table S2 shows the same pattern when intervention groups are excluded. The intervention therefore did not cause the improvement; mere presence or the questions did, consistent with the AI placebo effect [51]. The argument's strength is its use of a negative control embedded in the data; its weakness is the pseudo-random assignment the authors acknowledge.

## 6. Findings

**1. Stakeholders converge on OAI.** Nine ideation sessions produced the same pattern: observe, ask, then intervene, gently and privately. This is a participant-generated normative model, not an investigator-imposed one, and the authors preserve participant IDs and quotations to show its provenance.

**2. Asking is preferred, minimally distracting, and agency-preserving.** Of 17 under-participators asked, only 4 agreed the co-host was distracting while 10 disagreed. Engagement dropped with each question: 14 answered at least one, 11 the first two, only 7 all three — and of those 7, only one gave unstructured feedback. U10 reported being *more* honest because "it's an inanimate being," aligning with virtual-human disclosure work [59].

**3. Private interventions are acceptable for a subtle reason.** Both targets and bystanders wanted privacy: U6 said public display "puts people on the spot," U2 said "when you give it to everyone, everyone will just speak less and then no one is talking," and even frustrated under-participators worried about others' unease. Hosts were granted privileged information because of their "mandate" (H3: "a tool for the host to care for everyone"), though U3 warned "if you have a boss who doesn't like you, they can use it against you." Acceptability thus rests on a perceived role obligation, not on the data itself.

**4. Interventions failed to change behavior.** Only 1 of 3 over-participators looked at the co-host's messages, versus 4 of 4 hosts; two of three missed all messages despite 4-minute reminders. Feedback was rationalized away. The authors conclude that AI agents "exert little normative pressure" and that awareness feedback works mainly by making *peer judgment* salient [27] — something a private bot cannot do.

**5. Guidelines follow from the failures.** Distribute the burden of answering across users; keep questions yes/no to reduce cognitive load; make prompts more visually prominent for over-participators; and consider a phased design that threatens to make private interventions public if unheeded. The last is telling: it reintroduces precisely the social pressure users said they disliked.

## 7. Contributions

1. **The OAI framework**, operationalized from user data — the field's clearest statement that agent intervention should be gated by a check with the affected person, with each phase's key premises separately examined.
2. **Empirical evidence on gating**, including the finding that interactivity is preferred even under idealized inference, and that engagement decays with question count.
3. **Identification of the rationalization failure mode** and the "AI placebo" dissociation between subjective ratings and behavior, with implications well beyond meetings — especially for any system that assumes legitimate authority produces compliant behavior.

## 8. Critique, Limitations, and Open Questions

- **Formative, not confirmatory.** No hypotheses tested, no effects estimated for interventions that barely fired; the authors manually triggered interventions in 11 of 40 treatment participants, which complicates any causal reading.
- **Pseudo-random assignment.** Balance constraints and post-hoc treatment groups leave open group-composition confounds, as the authors admit.
- **Static permissions.** OAI operationalizes "ask" as a per-incident consultation fixed at build time. There is no notion of the *group* granting, limiting, revoking, or restoring authority over time — the ask is a prompt, not a right.
- **No third-party veto.** The ask goes to the person about to be acted upon; other members have no standing to block an intervention harming someone else. Conversely, the target cannot refuse attention from the agent on behalf of the group.
- **No embodiment or gaze.** A virtual co-host has no physical attention to refuse, so the "unwanted public exposure" of being looked at and named by an embodied agent is absent.
- **Cost side underexplored.** Drop-off in engagement (14 → 11 → 7) signals that frequent asking becomes its own burden; the paper treats frequency as a tuning problem.
- **Cultural boundaries.** Participants were US-based English speakers; the authors note that high power-distance cultures [41] may not answer the Ask phase honestly.

## 9. Relevance to the RFA Project

| RFA element | Relation to this paper |
|---|---|
| `PermissionChecker.decide()` gate | Nearest CCF-A antecedent: both gate action on a prior check; RFA cites OAI as the static baseline |
| Condition B — unanimous private grant | OAI's ask lifted from per-incident to authority level: the group asks once, persistently |
| Condition C — anonymous refusal + veto | Answers rationalization directly: instead of persuading acceptance, a hard private control the machine must obey |
| Revocable authority lifecycle | OAI has no lifecycle; RFA's grant/pause/revoke states are the contribution |
| H3 coordination-cost non-inferiority | The paper's silence on the cost of asking motivates measuring negotiation time |
| Neutral behavior whitelist | Rationalization suggests critical feedback backfires; our robot performs structural acts, not judgments |

**Relation.** Condition B is best described as "OAI, once, about everything." Making A vs B vs C a controlled ladder lets us decompose what OAI-style gating actually buys: A tests ungated intervention, B tests persistent collective authorization without ongoing refusal, C adds dynamic individual control.

**Divergence.** The rationalization finding is the strongest justification for our design choice. Houtti et al. tried to make feedback *acceptable*; when acceptance failed, the system had no recourse. RFA gives users an enforceable control instead — refusal does not require the target to be persuaded, only to be obeyed.

**Boundary.** We should not claim OAI "lacks" refusal as though it were a defect in their design; refusal was never their question. Frame as complementary: they solve *how to ask*; we solve *who holds the power*.

## 10. Differentiation and Citation Strategy

- **Related Work (agent intervention & permission):** cite as nearest prior work, with the sentence: *"Houtti et al. gate each intervention on a query to the affected participant — a design-time pattern. We make the authority to intervene itself a runtime, collectively negotiable resource: grantable, challengeable, revocable, and individually vetoed anonymously."*
- **Discussion:** cite the rationalization finding to explain why our refusal mechanism need not secure acceptance.
- **Use to justify Condition B** as above.
- **Honest boundary:** their system is text-based and virtual; ours is embodied and physically co-present. Their "ask" occurs after an inference about behavior; ours grants authority over a class of acts before any specific intervention.

## 11. What a Careful Reader Should Take Away

**Permission is not acceptance.** The paper's deepest lesson is that a legitimate, consensually designed intervention can still fail at the level of behavior. Users can endorse the ask, rate the meeting highly, and then discard the feedback entirely. For any system that claims to improve group behavior, measuring satisfaction is not enough.

**The source of pressure matters.** Private feedback from a machine lacks what DiMicco et al.'s public visualizations had: the looming judgment of peers. Users preferred low pressure, and that preference made the intervention ineffective — a genuine design tension the authors are right to foreground.

**Methods shape findings.** The decision to use over-inclusive triggers, manual intervention in two groups, and qualitative-first analysis was appropriate to a formative study but means the paper cannot tell us how often interventions work. Reading it as evidence that OAI "works" would be a category error.

**What RFA takes.** If acceptance cannot be assumed, the system architecture must make refusal cheap, private, and binding. That is the missing half of OAI: not a better ask, but a right that survives the answer.

## 12. Source Note

Compiled from the full paper text in `data/pdfs/02.txt` (all numbers, quotes, trigger rules, sample sizes, and limitations above are drawn from it) plus the ACM DL verified bibliographic record. No specific figures were invented. Footnoted survey omission (E1/E4) and the researcher-triggered intervention groups are the authors' own disclosures.

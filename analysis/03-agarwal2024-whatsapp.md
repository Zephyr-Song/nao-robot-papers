# Deep Reading Report 03 · Conversational Agents to Facilitate Deliberation (CSCW '24)

> **中文速览**：21 名印度 WhatsApp 用户的访谈 + WhatsMock 设计探针，围绕「agent 能否促进对有害内容的审议」。参与者一致要求匿名、欣赏 agent 中立性，并指出隐私与群体动态的张力、回声室中的无效性。RFA 以此作为匿名拒绝界面的 CCF-A 理论正当性来源，并把它从文字异步场景迁移到实体机器人在场、拒绝更难隐藏的情境。

---

# Deep Reading Report (English)

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | Conversational Agents to Facilitate Deliberation on Harmful Content in WhatsApp Groups |
| Authors | Dhruv Agarwal, Farhana Shahid, Aditya Vashistha (Cornell University) |
| Venue | CSCW '24 — PACM HCI 8, CSCW2, Article 491, 33 pages |
| DOI | 10.1145/3687030 (verified via ACM DL, 2026-11-29) |
| Venue rank | CCF-A (CSCW, PACM HCI) |
| Study scale | 21 semi-structured interviews (60–90 min each), design probe, design worksheet; ≈20 h audio, 190 pages of transcripts, 156 codes |
| Context | Urban and rural India; 12 female / 9 male; ages 20–42 (M = 28.1); 11 urban, 10 peri-urban/rural |
| Materials | Full paper text available locally (03.txt); all figures and quotes below are from it |

## 2. Research Topic and Motivation

**The topic.** How might a conversational agent help members of a private WhatsApp group **deliberate** — discuss openly and inclusively — harmful content circulating in that group: misinformation, hate speech, polarization, rumors, political or religious propaganda?

**Motivation.** WhatsApp's end-to-end encryption means the platform cannot moderate group content; responsibility falls on admins and members, yet admins rarely moderate [69] and members refrain from contesting to preserve offline social ties [16, 76]. The two established responses both fail. **Fact-checking** via tiplines is unscalable and addresses only factual claims, not subjective harm such as hate speech or polarization; moreover users keep fact-checks to themselves to avoid confrontation. **Moderation** is heavy-handed and risks fracturing the group. The authors propose a third way drawn from deliberative democracy: rather than removing content or declaring a truth, equip members to talk about it.

**The gap.** Prior CSCW work studied fact-checking and admin moderation in encrypted groups; deliberation as a *design goal* for conversational agents in private group chats was unexplored. Group-chat bots existed (Kim et al. [38, 39]) but only for non-sensitive topics — travel, ethical dilemmas, estimation. Kim et al. explicitly called for "specialized interventions" for divisive topics affected by social dynamics. The paper is also a deliberate Global South intervention: most group-agent research assumes Western organizational settings, while WhatsApp groups are the actual public sphere for hundreds of millions in India.

**Why this paper grounds RFA's anonymity argument.** It is a design-probe study: participants reacted to a concrete agent demonstration, so their reactions concern *design features*, not abstract values. The strongest and most unanimous reaction was about anonymity — and crucially, about how anonymity fails when group members can infer one another's identities.

## 3. Research Questions

- **RQ1:** How can we design a conversational agent to facilitate deliberation in WhatsApp groups?
- **RQ2:** Is community deliberation helpful in combating harmful content in WhatsApp groups?

RQ1 is a design-space question answered through participant customization of a probe; RQ2 is a normative question answered partly through participant judgments and partly through deliberative theory, since no system was deployed.

## 4. Study Design and Method

**Sampling and participants.** Convenience and snowball sampling, including a partnership with a non-profit in rural India; 21 users stopped at theoretical saturation. Twelve identified as female; ages 20–42 (M 28.1); smartphone ownership averaged 7.3 years and WhatsApp use 6.9 years; education ranged from high school or lower (3) to bachelor's (11) and master's (7); occupations included technicians, analysts, teachers, NGO workers, factory workers, and village leaders. Group sizes ranged from 4 to 200; small groups had strong ties, large ones weak ties.

**Design probe.** Built with WhatsMock, the probe showed a fictional "Best Friends Forever" group in which a member forwarded a message tagged "forwarded many times" — "All vaccinated people will die within 2 years," curated from a popular Indian fact-checking site. Participants then saw an example agent with three phases, adapted from facilitation-bot literature [38]:

1. **Activation:** on seeing harmful content, the agent posts an accuracy nudge — "Hi everyone! We should discuss the validity of this message. I will DM you to ask what you think about this message."
2. **Polling Opinions:** via DM, the agent asks members to rate accuracy on a 1–10 scale and provide reasoning, with the rating meant to force critical assessment even when content is factually true but harmful.
3. **Summarization:** the agent reports the average rating and anonymous opinions back to the group; the probe showed a four-hour delay, surfacing the time-consuming nature of deliberation.

The agent was given no name or profile picture to avoid biasing expectations. Deliberation was encouraged twice over: by soliciting anonymous opinions (prioritizing inclusivity under close ties [16, 54]) and by posting a summary to prompt reflection.

**Interviews.** Each 60–90 minutes, in person or on Zoom, in Hindi or English by preference, recorded with consent. After demographics and WhatsApp experience, participants were shown one of three harmful messages — COVID misinformation, a phishing scam, or politically polarizing content — and asked how they would respond to the agent. The final segment was a design worksheet, "Let's Design this Bot Together!", covering activation strategies, whom to contact, waiting time, no-response behavior, anonymization versus serialization, verbatim versus rephrased opinions, and whether to prompt further discussion. Compensation was INR 300 (≈$3.67).

**Analysis.** Transcribed and translated where needed; the first author conducted inductive thematic analysis, with co-authors periodically refining codes and merging them. The result was **156 codes** organized into **eight sub-themes**, then mapped onto Friess and Eilders' [19] three components — design, process, outcome — giving a hybrid inductive-deductive (abductive) design [71, 78].

**Ethics and positionality.** The authors chose a probe rather than Wizard-of-Oz or a working prototype specifically to protect privacy in private online spaces, and clarified that examples were misinformation not to be forwarded. They report decade-long experience with rural and urban communities in India and an emancipatory action research stance.

## 5. How the Argument Is Made

**Claim 1 — Deliberation is wanted but socially costly.** Evidence: participants affirmed the value of discussing harmful content but described why they stay silent — social risk, futility, effort. The warrant is the gap between stated values and described behavior; the agent is positioned as scaffolding that lowers those costs.

**Claim 2 — Anonymity is a precondition (the finding RFA leans on).** All participants agreed summary opinions should be anonymous. P13: "No, the names should not be mentioned... if it is the other way around, they will take offense to that." P2: "The most extremist voices are the loudest, and that does not represent the group." The evidential strength is that this was *participant-initiated* in reaction to the probe, and that participants went further — requesting randomized order, rephrasing, and editing to prevent de-anonymization by response speed or linguistic style. The mechanism RFA imports: anonymity removes the social cost of a position, enabling dissent public attribution would suppress.

**Claim 3 — Neutrality is the agent's license.** Participants appreciated that the agent asked rather than declared. P10: "If I say, 'Uncle you are wrong,' that's an issue. But if the agent states that a member said this might be false, that comes across as mild and acceptable." A polarized group will not trust a side-taking convener.

**Claim 4 — Tensions are structural, not incidental.** The paper names four: privacy versus group dynamics (automatic scanning vs. manual invocation); freedom of speech in private spaces (P5: flagging personal opinions "curtails" free speech); circulation of harmful content versus burden on users; user agency versus stopping circulation. These are presented as trade-offs to design around, not solvable bugs.

**Claim 5 — Deliberation's value is procedural.** The most theoretically ambitious move: with no facts established and no consensus reached, why bother? The authors turn to deliberative theory's shift from an outcome view [12, 24] to a procedural view [6], arguing that fairness, authenticity, diversity, and reasoned dialogue are valuable in themselves. That is an argument from theory, not from measured outcomes — a limitation the paper acknowledges through its own participants' skepticism.

## 6. Findings

**1. Activation is a three-way trade-off.** Heuristic triggers (forward tags, slurs, keywords, emojis, font styles) invite false positives; AI triggers (tone, learning from group history, matching sources) raise the question of why deliberate at all if the agent is omniscient — participants adjusted expectations when pressed. Manual anonymous invocation protects privacy and grants agency but, in small groups where members know one another's views, people could guess who triggered the bot, risking accusations. Participants therefore unanimously judged manual activation more suitable for larger groups. This is the privacy-versus-group-dynamics tension in its clearest form.

**2. Participation design skews whose voices count.** Asking everyone includes minorities but lets majority views dominate; random subsets reduce workload but risk excluding minorities. P10 proposed a hybrid: ask all members in groups up to ten, a random ten in larger groups. Participants overwhelmingly rejected both outsiders (no group context) and "senior" members (P6: seniority in WhatsApp is unmeasurable, since people change numbers).

**3. Duration shapes representation.** Most settled on one day, accommodating work schedules and time zones (P14). P11 warned that ending early on number of responses biases toward "vehement defenders" who reply quickly — a design decision that quietly determines whose voices are included.

**4. Responding is effortful and selective.** Participants wanted to research before answering (P14) but feared workload: P10 asked the agent to "cut out the verification part, the part that my grandmother can't do by herself." They proposed drop-down options, pooled notifications, and responding only at "peak events" — P10 distinguished COVID from a small "peak" around a divisive film. Many wanted to opt out by topic or group.

**5. Anonymity requires active engineering.** Randomized ordering prevents identification via response speed and prevents vehement responders clustering at the top. Participants noticed that punctuation and shorthand reveal close ties and asked for grammar fixing and removal of abusive words and emojis — while others insisted on verbatim text to preserve the "sanctity" of opinions. Many preferred a single intelligent paragraph (P7 would not "sit and read 30 different points"), or red/yellow/green visual summaries.

**6. Pitfalls are serious and acknowledged.** In close-knit groups, deliberation can be de-anonymized and spark bitterness; anonymity can license personal attacks; P11 noted "if it's a little hostile environment in general, it is going to be headed that way." P19 compared large groups to YouTube comments: "Anonymity doesn't matter... fights still break out." Some found flagging more useful than deliberation (P14: activation "tells me that there may be something fishy going on and then I will go and search for it"), and P7 judged deliberation futile in echo chambers targeting "the bell curve... people in the middle."

## 7. Contributions

1. An empirical account of what members of encrypted private groups want from a deliberation agent — a population and platform underrepresented in CSCW.
2. Design-probe-grounded requirements centered on anonymity and neutrality, including concrete mechanisms (randomized ordering, summarization, soft moderation such as disabling forwarding during deliberation).
3. A conceptual comparison of deliberation, moderation, and fact-checking under deliberative theory, plus four named design tensions.

## 8. Critique, Limitations, and Open Questions

- **Interview study, no behavior.** The distance between "I would use an anonymous channel" and actual use is a known gap; the authors themselves flag that findings are "anticipated behaviors and responses."
- **Single probe.** Reactions attach to one instantiation; alternative anonymity mechanisms were never compared. The probe's four-hour delay is an authorial choice that participants then reasoned about.
- **Theoretical inference.** The claim that deliberation has intrinsic procedural value is argued from theory, not measured; participants themselves preferred flagging and doubted efficacy against misinformation.
- **No embodiment.** Nothing involves a physical agent or visible attention. In a co-present group, a robot's gaze at a named person is observable by everyone — anonymity may be *harder* there, which this paper cannot speak to.
- **De-anonymization under close ties.** Participants explicitly noted that in small groups the trigger or opinion author can be inferred; the paper's own anonymity mechanism has a domain of applicability it does not resolve.
- **Open question for RFA.** If a robot stops calling on you, can the group tell who refused? Our behavioral answer — an undifferentiated pause — is precisely the hypothesis this setting could not test. That is a gap we fill, not a contradiction.

## 9. Relevance to the RFA Project

| RFA element | Grounded in this paper |
|---|---|
| Anonymous refusal interface as a concept | Unanimous finding: anonymity is the precondition for dissent in groups |
| Refusal events excluded from the public log | Privacy-vs-group-dynamics tension: exposure of the dissenter is the failure mode |
| Neutral robot behavior (whitelist, no stance) | Neutrality is the agent's license to operate |
| Low-effort refusal (one private action) | Participants demanded that AI *reduce* the effort of speaking up |
| H1 (freedom to refuse) as primary outcome | The anonymity → lower dissent cost → more dissent chain, instantiated in an embodied robot |
| RQ framing "privacy vs group dynamics" | Imported directly as RFA's core tension |

**Conceptual grounding.** The paper gives RFA its CCF-A-level warrant for treating anonymity as a *design requirement* rather than a nicety. Its most transferable finding is not simply "people want anonymity" but the mechanism: in groups with power differentials and offline ties, public attribution is what suppresses dissent, so anonymity must be engineered at the level of *observability*, not just at the level of labels.

**Adaptation.** RFA changes the medium. Our group is physically co-present and the agent is embodied, so attention is not a message but a visible orientation. Refusal cannot be hidden in a DM; it must be hidden in the *absence of a differentiated response*. The paper's discussion of response-speed and stylistic de-anonymization is the closest prior treatment of this problem, and it strengthens our decision to make refusal behaviorally silent.

**Boundary.** Cite as *motivating evidence from a different medium*, never as a finding about robots.

## 10. Differentiation and Citation Strategy

- **Related Work (anonymity & dissent)** and Introduction motivation: *"Prior CSCW work establishes that anonymity is what makes dissent affordable in groups [P3]; we ask whether the same principle protects members from a robot's public attention."*
- **Discussion:** interpret H1's behavioral results — rising anonymous written contributions in Condition C parallel the anonymity-to-dissent chain.
- **Differentiation sentence:** *"Agarwal et al. show group members want anonymity when deliberating contentious content in text; we design and test anonymity as a mechanism for refusing an embodied agent's attention in physically co-present discussion — a setting where refusal is observably harder to hide."*
- **Honest boundary:** no robots, no gaze, no live behavior; the paper's echo-chamber caveat also applies to our facilitator — unanimous groups may not need refusal controls.

## 11. What a Careful Reader Should Take Away

**Anonymity is relational, not technical.** The paper's sharpest contribution is showing that anonymity is not achieved by removing names. Response speed, writing style, and who triggered the bot all re-identify people. Any system claiming anonymity must design the *observable trace*, not just the metadata.

**The same affordance cuts both ways.** Anonymity enables dissent against powerful members and also permits personal attacks; visibility lets a group confront harm and exposes the dissenter. The authors' four tensions are not resolved by better engineering but by choosing which failure to prefer.

**Research methods matter ethically.** The authors declined a working prototype because deploying an unverified agent into private spaces was itself a harm. That decision is a reminder that "more ecologically valid" is not always "more responsible" — and it neatly explains why our own study can only test a low-stakes discussion task.

**What RFA takes.** The paper establishes the value but not the mechanism under embodied attention. Our contribution is to ask whether an anonymous refusal can survive the very visibility the paper identifies as the failure mode — and to measure the coordination cost of making it work.

## 12. Source Note

Compiled from the full paper text in `data/pdfs/03.txt`: participant demographics, probe design, phase structure, interview duration, 156 codes / eight sub-themes, participant quotations, design tensions, and the authors' limitations are all taken directly from it. Bibliographic verification via ACM DL. No specific figures or quotations were invented.

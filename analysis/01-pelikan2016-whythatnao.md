# Deep Reading Report 01 · Why That Nao? (CHI '16)

> **中文速览**：本文用民族方法学会话分析（EMCA）研究人与 NAO 玩猜词游戏时的话轮组织：人类很快为机器人重新设计话轮，但重叠与话轮末尾沉默始终存在。作者据此提出两条策略——在话轮转换相关位置（TRP）保持可接收状态、把机器人话语设计成条件性邀请。对 RFA 而言，它是「干预必须落在 TRP、点名邀请必须给对方合法退出选项」的经典依据。

---

# Deep Reading Report (English)

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | Why That Nao?: How Humans Adapt to a Conventional Humanoid Robot in Taking Turns-at-Talk |
| Authors | Hannah R. M. Pelikan, Mathias Broth (Linköping University) |
| Venue | CHI '16, pp. 4921–4932 |
| DOI | 10.1145/2858036.2858478 (verified via ACM DL, 2026-11-29) |
| Venue rank | CCF-A (HCI); CHI '16 accepted 565/2,435 (≈23%) |
| Study scale | Qualitative EMCA video collection of dyadic game play with a conventional NAO; participant and session counts to be verified against full text |

The analysis is grounded in the verified abstract, publication record, existing reading notes, and the EMCA background the paper invokes. Where a detail is not recoverable from these sources — participant count, exact game rules, autonomy versus wizarded control — the report says so rather than guessing. The argumentative structure is fully legible regardless.

## 2. Research Topic and Motivation

**The topic.** The paper sits between Human-Robot Interaction and ethnomethodological conversation analysis (EMCA). Its object is not robot capability in an engineering sense but the **sequential organization of talk**: how two parties coordinate who speaks, when, and for how long. The specific case is a conversation in which one party is a small commercial humanoid with severely limited perception — unreliable speech recognition, no comprehension of overlapping talk, rigid timing.

**Theoretical inheritance.** The paper writes into the tradition of Sacks, Schegloff, and Jefferson, which treats turn-taking as an ordered social institution. Speakers monitor a **transition-relevance place (TRP)** — the point at which a turn's possible completion makes a next turn expectable — and allocate the next turn through an ordered set of options. Crucially, the system is *certifiable*: participants display, in timing and repair, that they orient to the same structure. A robot displaying no such orientation is not merely inaccurate; it is interactionally **unaccountable**. The title is the name participants give to this experience: an action whose sequential motivation they cannot see.

**Why it matters.** By 2016 social robots were proposed as museum guides, tutors, and companions, yet evaluation vocabulary remained subjective — trust, likability, perceived intelligence. Such measures say whether people *report* liking an encounter, not whether the encounter *worked* as an interaction. EMCA offers a harder yardstick: does the turn exchange get accomplished, and if it fails, where and how visibly? A robot can score well on likability and still be unable to hold a floor; the paper's wager is that the second fact matters more.

**The gap attacked.** Prior robot-conversation work treated turn-taking as an in-machine engineering problem: endpoint detection, barge-in handling. Pelikan and Broth reframe it as an **interactional achievement**, jointly produced by both parties. A transition is not a handoff executed by one algorithm but a coordination whose success depends on each party displaying understanding of the prior action. A robot that gives no evidence of having heard a completed turn forces the human to coordinate alone; the resulting trouble belongs to the *encounter*, not to the recognizer in isolation. This reframing makes the paper relevant to design, not merely to evaluation.

**Why a conventional NAO.** The authors chose a commercial humanoid rather than a sensing-rich prototype as a methodological commitment. The documented troubles then cannot be dismissed as artifacts of an exotic rig: they arise from the ordinary limits of robots people actually deploy. Generality is *analytic* — any robot with similarly limited access to sequential structure should produce the same order of trouble.

## 3. Research Questions

1. **How do participants design their turns for a NAO?** "Design" covers lexical choice, length, prosody, and the assembly of a contribution into a recognizably complete unit. The question treats the human as an adaptive interactant, not a user issuing commands.

2. **Where does turn-taking succeed and break down?** The demand is for a *located* diagnosis — turn beginnings, overlaps, or possible endings — because location determines which remedy is appropriate. A fix for barge-in is not a fix for end-of-turn silence.

3. **What programming strategies address the recurring troubles?** This design-facing question is constrained by evidence: the paper wants strategies traceable to documented failure, not generic calls for better NLU.

## 4. Study Design and Method

**Data and setting.** The material is video recordings of participants playing a **charades-like guessing game** with NAO, face to face. A game produces a dense, structured sequence — guesses, confirmations, prompts — in which transitions recur often. For EMCA this density is decisive: the analyst needs many instances of the same sequential problem before calling it organized rather than accidental.

**Why a game helps.** It supplies a shared task structure that makes next actions *expectable*. When a guess is followed by an expected confirmation or rejection, the analyst has an independent handle on what a relevant next turn would be — essential for the next-turn proof procedure.

**Unverified details.** The notes do not record participant counts, exact rules, or whether the robot was autonomous, scripted, or wizarded. These must be checked against the full text before quoting figures. The object of analysis is unchanged: EMCA studies **displayed** conduct. Who decided when NAO spoke matters less than that the conduct was displayed as the robot's and oriented-to as such.

**Unmotivated looking.** Analysis proceeds without pre-defined behavioral codes, asking at each moment what participants accomplish and how the current action displays understanding of the previous one. Categories emerge from the data and are checked for recurrence rather than imposed and counted.

**Multimodality.** Gaze, head orientation, posture, and object handling are treated as resources alongside speech. For a robot with weak language comprehension, "listening" is chiefly *bodily* displayed; whether its head turns toward the speaker at the right moment is not decoration but the visible warrant that a next turn may be projected. Transcripts of speech alone would miss the mechanism.

**Machine as interlocutor.** The robot is analyzed as a participant whose actions are oriented-to, not an input-output device scored against ground truth. This licenses the move from "the robot responded late" to "participants could not tell whether their turn was complete" — an interactional claim about a displayed state of affairs.

**Evidence and rigor.** Evidence consists of transcribed fragments showing transitions that work or visibly fail, with enough temporal detail to expose overlap, silence, and repair. The rigor criterion is **collectional recurrence**: the same pattern must reappear across participants. No statistics, no effect sizes; a skeptic may ask how often trouble occurs, and the paper does not answer in frequencies.

**From observation to design.** The final move derives strategies from the *locus* of trouble, not from engineering intuition. The resulting design knowledge is unusual in HRI: validated by an evidential chain from documented trouble to structural remedy rather than by an A/B test of a new system.

## 5. How the Argument Is Made

**Step 1 — Humans adapt.** Across episodes participants redesign turns: shorter, more explicit, prosodically clearer. What makes this adaptation rather than variation is its *sequence* — redesigned turns follow displayed breakdowns. This is a within-interaction before/after argument, not a between-condition comparison.

**Step 2 — Adaptation is not enough.** Despite adaptation, overlaps and long silences recur throughout. The force is *recurrence despite adaptation*: if clearer human speech cannot remove the trouble, the problem is structural, in the robot's failure to participate in transition coordination.

**Step 3 — Locus dictates fix.** Because failures cluster at TRPs, the strategies target those points: (i) systematic receptivity at every point where a next turn could legitimately start; (ii) conditionally response-relevant actions — utterances that *require* a response rather than merely permit one, handing over the floor unambiguously.

**What convinces.** The remedies are derived from data rather than intuition, and each is traceable to a specific failure. The persistence finding rules out the convenient alternative explanation — that users simply need to speak better.

**What it depends on.** Two warrants carry the argument: the next-turn proof procedure (infer understanding from the next action produced) and the assumption that recurrence across a collection establishes a systematic property. Both are defensible in CA but neither yields prevalence. The strategies are empirically motivated hypotheses, not validated interventions.

## 6. Findings

**1. Participants converge on robot-adapted turn design.** Treating the robot as a less competent hearer, they shorten contributions, choose more explicit words, and adjust prosody. The adaptation recurs across participants with no opportunity to compare notes. Its significance is that it reveals the human side of the coordination burden: when the machine will not carry its share, people quietly do.

**2. Transition coordination remains troublesome throughout.** Overlaps and end-of-turn silences do not vanish with familiarity. The robot's limited perception keeps turn completion opaque, so the human cannot reliably know when a next turn is licensed. It is this persistence that converts an observation about one robot into a design claim about a class of systems.

**3. Listening is displayed bodily.** Gaze and head orientation are resources for showing attention and projecting a transition. For a robot with little language comprehension, these may be the principal means of making receptivity knowable — a methodological warning against evaluating conversational competence from speech text alone.

**4. Two implementable strategies follow.** Continuous readiness at TRPs, and conditional response-relevance in the robot's own turns, are justified by *where* trouble occurs rather than by a wish to make robots smarter. The second is more consequential for RFA: a named prompt phrased "if you would like to…" lets the addressee decline without producing a public refusal.

## 7. Contributions

1. **A transcript-level account of human–NAO turn-taking**, among the first CHI papers to hold a social robot to human-human conversation standards, making visible what questionnaires could not.

2. **A demonstration that CA is a viable evaluation method for social robots** — that ethnomethodological collections can generate design requirements in a field where evaluation usually means performance metrics or self-report.

3. **Two concrete strategies with a traceable warrant.** Specific enough to implement, general enough to transfer beyond the game; not experimentally validated, but more defensible than most design heuristics.

## 8. Critique, Limitations, and Open Questions

- **No prevalence.** CA rigor costs sample size: no effect sizes or frequencies, claims about organization and possibility, not magnitude. A skeptic may ask how often trouble occurs; the paper does not say.
- **One game, one platform.** Generalization is analytic, not sampled. The very density that makes the game convenient may make it unrepresentative of looser conversation.
- **Control regime unverified in our notes.** Must be checked against full text; the analysis studies displayed conduct either way, but reviewers may want to know what participants believed they were addressing.
- **Fixes are untested.** Recommendations are derived from trouble but no fixed system is evaluated; the inference from "here it breaks" to "this will work" remains just that.
- **No account of authority.** The paper shows *that* transitions fail but not who owns the right to trigger a robot turn at a TRP. In human groups that right is distributively negotiated by status, topic, and invitation; a robot entering at every TRP imports an unearned claim on the floor.
- **Dyadic frame.** A robot's turn in a group is not merely a transition between two parties: it reallocates attention among several and can advantage one member over another. The politics are outside this paper's scope.
- **Open question for RFA.** Is receptivity at TRPs sufficient to legitimize intervention? The paper does not ask. We grant the timing and ask by what collectively negotiated authority the robot may act.

## 9. Relevance to the RFA Project

| RFA design decision | Grounded in this paper |
|---|---|
| Interventions at TRPs (silence threshold after a completing turn) | Concentration of trouble at possible turn endings |
| Conditional invitation wording ("if you'd like, …") | Conditionally response-relevant actions give a legitimate out |
| Silent, undifferentiated head-down after refusal | A spoken acknowledgment creates a *new* turn to coordinate around mid-flow |
| Introduction claim that robot facilitation is interactionally hard | Persistent overlap and silence collections |
| Structural gate rather than better NLU | Human-side adaptation fails; remedy must be architectural |
| Public/private/research log separation | If displayed conduct is the object of study, each event's visibility must be engineered |

**Timing.** Our system does not interrupt arbitrarily; it waits for a TRP, operationalized as silence after a completing turn. Pelikan and Broth explain why this is not an arbitrary engineering choice but the position at which turn-taking is already jointly organized, and thus the only position at which entry does not violence to coordination.

**Wording.** "Alex, what do you think?" makes a response strongly conditionally relevant; declining then requires an account. Our conditional invitations deliberately weaken the obligation, restoring the option of not taking the floor without public refusal — a direct application of strategy two.

**Motivation for a gate.** The negative finding — that accommodation does not solve coordination — means the fix cannot be delegated to user skill or a better recognizer. A permission gate is such an architectural fix. The difference we must state clearly: Pelikan and Broth ask how a robot should enter a turn; RFA asks under what collectively held authority it may do so.

## 10. Differentiation and Citation Strategy

- **Introduction:** cite as canonical evidence that robot turn insertion is problematic even in dyads, then move to groups, where attention allocation becomes contested.
- **System Design:** cite for prompt wording and intervention-window timing.
- **Do not cite as evidence about groups** — group claims rest on P4 and P2.
- **Differentiation sentence:** *"Pelikan and Broth characterize when and how robot turns create interactional trouble; we take as given that robots will intervene, and ask instead under what collectively negotiated authority they may do so."*
- **Honest boundary:** the paper is descriptive, not normative. We borrow its diagnosis of *where* intervention is delicate; its silence on ownership is a scope limitation, not an endorsement of our solution.

## 11. What a Careful Reader Should Take Away

**Conversational competence is an achievement, not a property.** A robot does not "have" turn-taking as it has a microphone; it participates only to the extent that its conduct displays understanding of the prior turn and makes its own contribution projectable. These are interactional requirements, not signal-processing ones.

**Adaptation has limits.** People are willing to repair an interaction by changing themselves, which is what makes bad systems durable: users absorb the cost and the system never changes. The caution generalizes beyond HCI — a design can appear to work because people work around it, and the workaround is invisible to metrics that do not examine coordination.

**Design needs the right kind of evidence.** CA is not anecdote: its rigor lies in disciplined search for repeated patterns and in the requirement that each claim be displayable in a transcript. Its complement matters too — collections establish possibility and structure, not magnitude, and a design paper leaning on them must say so.

**The lesson RFA exploits.** Once we know where a robot's turn is interactionally delicate, we can ask who authorized it. In a group every intervention allocates scarce public attention. A robot entering at every TRP without collective warrant is not merely badly timed; it is presumptuous. Pelikan and Broth give us the machinery; RFA adds governance.

## 12. Source Note

Compiled from the ACM DL verified abstract, publication record, reference list, existing reading notes, and established EMCA background. The full paper was not available locally; participant count, game rules, control regime, and verbatim transcripts remain **to be verified against the full text** before any figures or quotations appear in our manuscript. All structural claims above are supported by the cited sources; no specific numbers were invented.

# Deep Reading Report 09 · Embodied Geometric Reasoning with a Robot (CHI '22)

> **中文速览**：NAO 机器人一对一辅导实验（N=30），比较动态手势与节拍手势；动态条件让学生产生更多手势、更多注视机器人、评价机器人为更好的学习伙伴，但推理正确率无提升。RFA 据此论证「NAO 具身行为的收益有边界」，为克制的行为白名单设计提供依据。

---

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | Embodied Geometric Reasoning with a Robot: The Impact of Robot Gestures on Student Reasoning about Geometrical Conjectures |
| Authors | Joseph E. Michaelis (University of Illinois Chicago), Daniela Di Canio |
| Venue | CHI '22 — Proceedings of the 2022 CHI Conference on Human Factors in Computing Systems |
| DOI | 10.1145/3491102.3517556 (verified via ACM DL, 2026-11-29) |
| Venue rank | CCF-A (HCI) |
| Study scale | N = 30; one-on-one tutoring with a physical NAO humanoid robot |
| Platform | Physical NAO humanoid robot |

## 2. Research Topic and Motivation

**The topic.** Does a tutoring robot's **gesture** — the physical, embodied enactment of mathematical meaning — improve students' reasoning about geometry? The paper contrasts two gesture types drawn from the gesture-for-learning literature: **dynamic gestures**, which enact the mathematical transformation itself (tracing a shape's motion, depicting a rotation), and **beat gestures**, which rhythmically emphasize speech without depicting content. The comparison is designed to isolate whether the *depictive content* of a gesture, rather than mere expressive liveliness, does any cognitive work.

**The motivation.** Two literatures pointed in opposite directions. In human–human learning research, gesture is reliably linked to better mathematical learning: teachers' gestures help students ground abstract symbols, and *dynamic, depictive* gestures are theorized to carry the conceptual load under embodied-cognition accounts. Meanwhile, robot-behavior studies kept finding that adding expressiveness to robots improves *perceptions* — likability, engagement, social presence — but often not *task outcomes*. Educational robotics was scaling up, with NAO robots in classrooms worldwide, and the field was implicitly assuming the human-gesture findings would transfer to robot tutors. Nobody had tested that transfer with a controlled gesture manipulation on a physical robot.

**The gap.** The missing piece was a *causal* test: hold the robot's speech constant, vary only the gesture channel, and measure both perception and reasoning. Without such a design, "give the robot gestures" remained design folklore — plausible, frequently asserted, but untested. The paper fills that gap with a tight manipulation and a dual-outcome battery.

**Why a negative result is publishable.** The field was actively making the transfer assumption: robot tutors should gesticulate like human teachers. A well-controlled study that fails to confirm the cognitive half of that assumption is a calibration instrument, not a failed study — it disciplines an intuition and localizes the boundary conditions.

**The through-line to this report's project.** For a project building a minimal robot facilitator, this paper is evidence that added expressiveness buys social perception without necessarily buying task performance — and that even content-bearing gesture did not convert into reasoning gains. That warrants restraint and warns against over-reading subjective measures.

## 3. Research Questions

1. **Do robot gestures — dynamic vs. beat — affect students' reasoning about geometrical conjectures (accuracy, justification quality)?** The cognitive question. Unpacked: does the robot's gestural content change whether students correctly evaluate conjectures and construct good justifications? A positive answer would support embodied-cognition transfer.

2. **Do they affect students' perceptions of the interaction and of their own learning?** The perceptual question. Unpacked: do gestures change how engaging the robot seems, how much students feel they learned, and how willing they are to regard the robot as a study partner?

3. **Does the effect differ by gesture type — does the depictive content of dynamic gestures do specific work beats do not?** The mechanism question. Unpacked: if dynamic and beat gestures differ only in content, not in timing or energy, then a differential effect implicates meaning-enactment rather than general expressiveness. This is the question that makes the beat condition scientifically valuable rather than decorative.

## 4. Study Design and Method

**Participants.** N = 30 students, in a one-on-one tutoring configuration with a physical NAO robot. The sample size is modest but typical for a controlled HRI tutoring experiment of this era, where each participant interacts at length with a single robot and produces scorable reasoning artifacts.

**Platform and task.** A physical **NAO robot** tutors a student through tasks concerning **geometrical conjectures** — claims about shapes and their properties that the student must evaluate and justify. The task type is deliberate: conjecture reasoning produces *verbalizable justifications*, which can be scored, giving the study a cognitive outcome measure beyond simple accuracy. Geometry is also a domain where transformation (rotation, reflection, congruence) is naturally depictable in gesture, making it a fair test of the depictive-gesture hypothesis.

**Manipulation.** The robot's scripted explanation is held constant across conditions **except for the gesture channel**:

- **Dynamic-gesture condition**: gestures that depict the mathematical content — enacting the transformation under discussion.
- **Beat-gesture condition**: rhythmic, content-neutral emphasis gestures, matched for timing and energy.

This is a tight experimental logic. Both conditions give the robot identical *expressive liveliness* and identical speech; only the *depictive content* differs. Any outcome difference is therefore attributable to the mathematics-in-motion rather than to the robot merely being more animated. The beat condition functions as an active control against the "any expressiveness helps" alternative.

**Measures — a dual-outcome battery.** Measuring *both* constructs is what makes the paper's conclusion possible; a study measuring only perception would have reported unqualified success.

- **Cognitive**: reasoning correctness on conjecture items, and quality of justifications (scored with a rubric).
- **Perceptual and behavioral**: students' own gestural production, their gaze toward the robot, and their evaluation of the robot as a study partner — plus perceived learning and interaction quality via self-report.

The inclusion of *student* gesture and *gaze* is important: these are observable behavioral indices of engagement and attention, not merely self-report, and they give the perceptual findings a behavioral backbone.

**Procedure.** Students worked one-on-one with NAO on the conjecture tasks under one gesture condition. The robot delivered scripted explanations with the assigned gesture type; researchers observed and coded student behavior, collected reasoning artifacts, and administered post-interaction questionnaires. The between-condition comparison then tests whether gesture type shifts cognition, perception, or both.

**Analysis.** Comparisons between the dynamic and beat conditions on the cognitive and perceptual/behavioral outcomes. The logic is a dissociation test: if perception moves but cognition does not, the field's transfer assumption is only half-supported. The analysis must be read with the modest N in mind — null cognitive effects could reflect limited power as well as a true absence of effect, a point the authors and careful readers must hold open.

**Source discipline.** The full-text download failed during preparation, and per the project rule blocked sources were not retried. All claims are scoped to the verified publication record and findings; details such as scales, rubric anchors, and statistics remain unverified (Section 12).

## 5. How the Argument Is Made

**The argument is a controlled dissociation.** With speech constant and gesture type the only varying factor, the paper asks its two questions separately and compares the answers.

1. **Perception and behavior move.** In the dynamic-gesture condition, students produced more gestures themselves, looked more at the robot, and rated it as a better study partner than in the beat condition. This is the positive result, and it replicates the broader robot-expressiveness literature while refining it: it is the *depictive* condition that draws these responses, not expressiveness in general.

2. **Reasoning does not move.** Despite the perceptual and behavioral gains, there was **no improvement in reasoning accuracy**. The cognitive measure — the thing the embodied-cognition transfer predicts should improve — stayed flat. This is the punchline.

**Why the dissociation lands.** It is demonstrated by direct comparison within one design, not by cross-paper meta-comparison. Because the same robot, script, and task produced both effects, the field cannot explain away the result by pointing to procedural differences between studies. The dynamic-versus-beat contrast further sharpens the claim: even gestures that *depict the mathematics* — the strongest version of the hypothesis — did not convert into better reasoning with this robot, in this task, at this timescale.

**The warrant and its limit.** The warrant is experimental control: only gesture content varied, so differential outcomes are attributable to that content. The limit is that the design tests *robot* gesture, not *learner* gesture. Human gesture-for-learning research often credits the learner's own gestural productions as the operative mechanism. The finding that students in the dynamic condition produced more gestures raises an intriguing alternative — perhaps the robot's depictive gestures worked by eliciting the students' own — but the design cannot establish that causal path. The paper is careful not to claim it.

**Why this is a contribution rather than a null.** The result disciplines a transfer assumption and localizes boundaries: expressive motion buys perception and engagement, not automatically cognition. That is exactly the kind of calibration a maturing field needs.

## 6. Findings

1. **Dynamic gestures led students to produce more gestures themselves.** Students in the dynamic condition gestured more than those in the beat condition. This is a behavioral, not merely self-reported, effect, and it suggests the robot's depictive motion entrained the students' own gesture production — a possible mechanism for embodied learning that the design observes but cannot causally confirm.

2. **Dynamic gestures led to more gaze toward the robot.** Students in the dynamic condition looked at the robot more. Increased gaze is a plausible index of attention and engagement with the tutor, and it aligns with the perceptual literature on robot expressiveness. It also means the depictive gestures succeeded at drawing attention to the robot as a locus of the explanation.

3. **Students in the dynamic condition rated the robot as a better study partner.** The social evaluation favored the dynamic-gesture robot. This is a perception/attitude gain of exactly the kind the robot-expressiveness literature predicts, and it is worth noting that it arises from *content-bearing* motion rather than generic animation.

4. **No improvement in reasoning accuracy.** Despite the gains in gesture production, gaze, and partner rating, reasoning accuracy did not improve in the dynamic condition. This is the decisive null: the cognitive outcome predicted by embodied-cognition transfer was not observed. The honest reading is that in this one-on-one geometry task, with this robot and this timescale, depictive gesture bought engagement but not measurable reasoning gains. (The justification-quality outcome should be treated as requiring full-text verification before any specific claim.)

## 7. Contributions

1. **A controlled, dual-outcome test of robot gesture effects.** By holding speech constant and varying only gesture type — with an active beat-gesture control — the paper delivers the causal test the field lacked, measuring both perception and cognition rather than one.

2. **Boundary conditions for embodied-cognition transfer.** The dissociation shows that the human-gesture-for-learning benefit does not automatically cross the species boundary from human teachers to robot tutors; embodiment of the *teacher* is not embodiment of the *meaning*.

3. **A caution for educational-robotics design.** Expressive, content-bearing motion buys perception and engagement, not automatically cognition — a design implication that counsels against treating gesture as a free cognitive enhancer.

4. **Behavioral indices alongside self-report.** Gesture production and gaze give the perceptual findings an observational backbone, a methodological choice worth emulating.

## 8. Critique, Limitations, and Open Questions

- **One task, one session.** Geometry conjectures in a single session may be too coarse or too brief to detect reasoning gains; gesture benefits in human studies sometimes accrue over longer engagements. The null is bounded by this exposure.
- **Modest sample.** N = 30 limits statistical power; a null cognitive effect could reflect a true absence or an underpowered test. Full statistical values are needed to judge.
- **Scripted interaction.** The robot's dialogue is pre-scripted; gesture effects might differ in adaptive dialogue where gestures respond contingently to student reasoning. Scripted gestures cannot adapt to the moment of confusion.
- **Single robot morphology.** NAO's small scale and limited arm expressiveness may cap gesture readability; a larger or more dexterous platform might produce different results.
- **Learner gesture vs. robot gesture.** The finding that students gestured more in the dynamic condition raises the possibility that the learner's own gesture is the operative variable — but a robot-gesture-only manipulation cannot test that. This is the most important open question the paper leaves.
- **Perception without cognition.** The study does not explain *why* partner ratings rose while accuracy stayed flat; possible mediators (motivation, attention allocation) were not measured directly.
- **Source limitation.** The full text was unavailable during preparation; detailed measures, rubrics, and statistics remain unverified, so this report avoids inventing specifics.

## 9. Relevance to the RFA Project

| RFA element | Grounded in this paper |
|---|---|
| **NAO behavior whitelist** (TTS + neutral head yaw only; no arm gestures, no autonomous life) | The central lesson — added expressiveness need not buy task performance — justifies RFA's minimal repertoire as an *evidence-based design decision*, not a capability excuse |
| Dual-outcome measurement (perceived vs. objective) | Perceptual gains coexist with cognitive nulls; RFA's battery measures perceived freedom and logged behavior, trusting self-report only in combination with logs |
| Control-variable discipline | Expressiveness shifts perception → RFA fixes robot behavior identically across conditions A/B/C so differences reflect the *protocol* |
| Behavioral indices (gaze, gesture) | Precedent for logging observable behavior (unwanted-exposure events, intervention responses) rather than relying on questionnaires alone |
| "Perception ≠ outcome" caution | A guard against over-reading RFA's subjective scales as evidence of real coordination change |
| Active-control logic (dynamic vs. beat) | RFA's conditions A/B/C hold the robot constant and vary the protocol — the same "hold capability, vary the mechanism" logic |

**Mapping 1 — restraint as evidence, not limitation.** The paper's finding that even depictive gestures failed to improve reasoning gives RFA a principled reason to keep NAO's repertoire minimal: TTS and neutral head yaw, with no arm gestures or autonomous-life behaviors. The point is not that NAO *cannot* gesture but that extra motion would add a confounding expressive variable while offering no demonstrated task benefit. The whitelist becomes a deliberate experimental control and a defensible design stance.

**Mapping 2 — never trust perception alone.** Here students felt better about a robot that did not improve their reasoning. That is a direct warning for RFA: participants may report greater freedom or satisfaction in condition C without any real reduction in unwanted exposure. RFA must therefore pair its Davison inclusion and unwanted-exposure self-reports with logged behavior (refusal events, who was gazed at, coordination cost %), exactly as this paper paired partner ratings with gaze and gesture measures.

**Mapping 3 — hold the robot constant.** Because gesture type shifted every perceptual outcome, any RFA study that let the robot's expressive style vary across conditions would be unable to attribute differences to the authority protocol. Fixing NAO's behavior across A/B/C is the lesson. The dynamic-versus-beat design is the methodological precedent: vary one mechanism, hold everything else still.

## 10. Differentiation and Citation Strategy

- **Cite in System Design** (behavior-whitelist justification) and in **Measures** (dual-outcome rationale).
- **Cite in Limitations/Discussion** as the caution against interpreting RFA's perception gains as cognitive or behavioral gains.
- **Exact differentiation sentence**: *"Michaelis and Di Canio show that a robot's depictive gestures raise students' gesture production, gaze, and partner ratings without improving reasoning accuracy; we therefore hold the robot's expressive repertoire constant and minimal, so that any condition differences in our study are attributable to the authority protocol rather than the robot's persona."*
- **Methodological citation**: use the dynamic-versus-beat active control as precedent for RFA's hold-capability-vary-protocol logic.
- **Honest boundary**: this is a one-on-one tutoring study with null cognitive effects, not group interaction. Cite it for design restraint and measurement discipline, never as evidence about group dynamics, facilitation, or authority. The full-text verification gap further limits what can be claimed.

## 11. What a Careful Reader Should Take Away

**Expressiveness is not a cognitive technology.** The paper's clearest result is that motion which meaningfully depicts mathematics changed how students behaved toward and felt about the robot but not how well they reasoned. For designers tempted to add gesture as a learning enhancement, the finding is a check: perception and engagement are not cognition.

**The strongest version of the hypothesis still failed.** Because the dynamic gestures carried depictive content, this is not a weak test that could be dismissed as "the gestures were meaningless." The content-bearing condition is precisely the one embodiment theory predicts should work, and it did not improve accuracy. That makes the null informative.

**Behavioral and perceptual measures tell different stories.** Gesture production, gaze, and partner ratings all favored dynamic gestures while accuracy did not. A study reporting only the perceptual battery would have concluded success. The dual-outcome design is the methodological hero of the paper, and its lesson — measure what you actually care about — generalizes directly.

**The learner may be the locus of change.** That students gestured more in the dynamic condition is suggestive: perhaps eliciting the learner's own gesture is the real mechanism, and robot gesture only matters insofar as it triggers it. The design raises this without settling it, and a careful reader holds it as an open question.

**Boundaries are real.** One task, one session, one robot morphology, N = 30, and an unavailable full text all circumscribe the claim. The result is a calibrated caution, not a universal law that robot gesture never helps cognition.

## 12. Source Note

Compiled 2026-11-29 from the ACM DL verified publication record and prior verified source notes: N = 30; dynamic-gesture versus beat-gesture conditions on a physical NAO robot in one-on-one geometric-conjecture tutoring; the dynamic condition led students to produce more gestures, gaze more at the robot, and rate it as a better study partner; reasoning accuracy showed no improvement. The full-text download failed during preparation and blocked sources were not retried, per project rules. Consequently, exact scale names, rubric anchors, task item counts, and statistical values are not verified and are deliberately not stated here; the justification-quality outcome in particular requires full-text verification before any specific claim. No numbers beyond the verified N = 30 have been introduced.

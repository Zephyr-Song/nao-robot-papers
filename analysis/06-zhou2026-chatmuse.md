# Deep Reading Report 06 · ChatMuse (UIST '26)

> **中文速览**：MR 主动式 AI 分析全员言语/非言语线索，为佩戴头显的那位用户主动提供行为建议；within-subject + focus groups（6 组，N=18）；7 项收益。证明「主动 agent + 群体对话」是 UIST 认可赛道。

---

# Deep Reading Report (English)

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | ChatMuse: Supporting In-Person Small-Group Conversation Experience with a Proactive Assistive AI Agent in Mixed Reality |
| Authors | Shaoze Zhou, Joaquin Frangi, Diana Nelly Rivera Rodriguez, Rawan Alghofaili, et al., with senior authors including Renkai Ma, Christine Lætitia Lisetti, Chen Chen |
| Venue | UIST '26 — Proceedings of the 39th Annual ACM Symposium on User Interface Software and Technology, Article 122, pp. 1–19 |
| DOI | 10.1145/3830398.3830487 (verified via ACM DL, 2026-11-29) |
| Venue rank | CCF-A (HCI) |
| Acceptance context | UIST '26 paper rate: 252/1,259 ≈ 20% |
| Session | "Supporting Conversation and Collaboration" family, UIST '26 |

## 2. Research Topic and Motivation

**The topic.** In-person small-group conversation is a core social skill and a chronically difficult one: balancing turn-taking, reading the room, finding things to say. ChatMuse asks how a **proactive AI agent**, delivered through a mixed-reality headset, can support *one participant* in those conversations — in real time, with behavioral suggestions overlaid on the physical scene.

**The motivation.** Prior conversational-support systems clustered in two regimes: (a) post-hoc coaching (feedback after the conversation), which cannot change the conversation as it happens, and (b) text-chat assistants, which lack access to the physical, embodied texture of in-person talk. Meanwhile, MR headsets with passthrough finally made it possible to *see* the room while augmenting it. The opportunity: an agent that senses the group's verbal and nonverbal state and coaches one member live.

**The gap the paper attacks.** Whether live, proactive behavioral guidance actually helps — and how it should be presented without being distracting, creepy, or socially disruptive — was untested at system maturity. In particular, the *presentation* question (where does information go so it helps without occluding the human cues the user must attend to?) had no validated answer.

## 3. Research Questions / Aims

1. Can a proactive MR agent measurably improve a wearer's engagement and contribution in small-group conversation?
2. How should supporting information be presented (placement, timing, content type) for in-person group settings?
3. What benefits and costs do users experience with live conversational coaching?

## 4. Study Design and Method

**The system.** ChatMuse analyzes **verbal and nonverbal cues from all conversation participants** (speech content, speaking dynamics, and presumably gaze/turn signals) and **proactively** presents guidance to the supported (headset-wearing) user: recommended speech examples and suggested nonverbal behaviors, displayed as an **information panel positioned above a conversation partner's head** — deliberately placed so the partner's face remains visible in passthrough and is not occluded. Critically, the system is adaptive in a second loop: **the wearer's behavioral responses are fed back to improve subsequent support** — the agent learns what guidance this user acts on.

**The study.** Two complementary methods, both qualitative-leaning:

- **Within-subject studies** with six participant groups (N = 18): groups conversed under supported vs. unsupported conditions with the same membership, letting each participant serve as their own comparison and letting the authors observe group-level interaction patterns under both regimes.
- **Focus groups** with the same six groups to unpack experienced benefits, annoyances, and social consequences.

**Design rationale visible in the setup**: supporting one member of an *unmodified* trio (the other two wear nothing) is the honest deployment scenario — the system must work amid people who did not consent to being analyzed, which makes the interaction's social surface genuinely realistic.

## 5. How the Argument Is Made

**Argument 1 — Support helps (within-person evidence).** The within-subject design anchors the benefit claim: each participant experiences both conditions, so reported and observed differences in engagement/contribution are attributed with participant-level control rather than cross-group confounds. The paper reports **seven key benefit themes** for engagement and contribution.

**Argument 2 — Presentation matters (design-feature evidence).** The panel placement finding — above the partner's head, face unoccluded — is argued from the dual need to read partner cues *and* receive guidance: occluding the face would destroy exactly the nonverbal channel the system relies on and coaches. This is an argument from functional interdependence: the *display* must preserve what the *sensing* coaches you to attend to.

**Argument 3 — Proactivity is viable but must be earned.** The system acts without being asked (proactive), which risks intrusiveness. The paper's evidence that this is acceptable rests on the adaptive loop: guidance that tracks the user's actual behavior is experienced as relevant rather than nagging. The claim is therefore conditional — proactivity works *when the agent demonstrably reads the room*.

**Evidentiary character**: like most UIST system papers, the argument is *feasibility + design exploration* (a new interaction space shown workable, with benefits and design principles extracted), not hypothesis testing. The within-subject comparison supplies directional quantitative support; the focus groups supply the interpretive depth; no confirmatory statistics are the backbone.

## 6. Findings (condensed)

1. Seven benefit themes for a supported wearer's engagement and contribution.
2. Information placement above the partner's head (face-visible) as a viable overlay pattern for in-person conversation support.
3. A closed adaptive loop (user responses → future guidance) as the mechanism that keeps proactive suggestions relevant.
4. Demonstration that supporting one member of a physically co-present group is feasible and experienced positively.

## 7. Contributions

1. ChatMuse — a working MR system for live, proactive small-group conversation support.
2. A design exploration of the "one-supported-member" interaction space, with presentation principles.
3. Empirical evidence (within-subject + focus groups) that the paradigm helps the supported user.

## 8. Critique, Limitations, and Open Questions

- **Asymmetric support**: only the wearer is helped; the system creates a *capability asymmetry* inside the group — supported members may out-perform unsupported ones on coached dimensions. What this does to the group's fairness is not studied.
- **No user-side control over the agent**: the wearer can presumably ignore suggestions, but there is no model of the wearer *governing* the agent (muting, limiting, revoking its sensing); proactivity is accepted or endured, not negotiated.
- **Bystander sensing**: the two non-wearing participants are sensed (verbal/nonverbal) to inform guidance aimed at someone else — a consent structure the paper does not center.
- **No embodiment, no public attention**: MR support whispers to one person; nothing in it *publicly singles someone out*. The harms RFA targets (public naming, directed gaze) are absent from this design space.

## 9. Relevance to the RFA Project (detailed mapping)

| RFA element | Grounded in this paper |
|---|---|
| Venue legitimacy for "proactive agent + group conversation" | A UIST '26 paper in exactly this space — citable evidence that RFA's home venue embraces the topic |
| The "who benefits / who is exposed" asymmetry | ChatMuse's one-supported-member model sharpens RFA's opposite commitment: authority and protection for *everyone* in the group |
| Presentation/visibility design principle (support must not occlude human cues) | Analogous to RFA's refusal-visibility principle: the refusal must not occlude the social reality the group relies on (robot continues neutrally) |
| The adaptive loop (behavior → future support) | Methodological inspiration for RFA's log-driven analysis of refusal patterns feeding system tuning |
| A systems contrast for the Discussion | "ChatMuse coaches one person's contribution; RFA governs everyone's exposure" — a crisp positioning sentence |

## 10. Differentiation and Citation Strategy

- **Cite in Related Work (proactive agent support for group talk)** as the current UIST benchmark for proactive intervention in live conversation.
- **Differentiation sentence**: *"ChatMuse supports a single wearer's contributions through a private channel; RFA asks the orthogonal question — who may direct the group's public attention, and how members refuse it — shifting from assistive whispering to governable, embodied intervention."*
- **Cite in Evaluation design** as an example of UIST-accepted within-subject + focus-group structure (RFA's between-subjects controlled design is deliberately stronger on causal claims, which is worth a sentence).
- **Honest boundary**: ChatMuse is a *different problem* (helping contribution) than RFA's (governing attention); the citation should never imply it failed to solve RFA's problem — it wasn't trying to.

## Source Note

Compiled 2026-11-29 from the ACM DL verified abstract (sensing scope, proactive guidance, adaptive loop, panel placement, within-subject + focus groups, 6 groups N=18, seven benefits) and the proceedings session structure. The exact benefit-theme list and statistical treatment must be verified against the full text before quotation.

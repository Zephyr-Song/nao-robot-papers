# Deep Reading Report 04 · Robots in Groups and Teams: A Literature Review (CSCW '20)

> **中文速览**：群体 HRI 系统性综述；界定机器人角色分类；微小非言语行为显著影响群体动态；「双重影响」框架。RFA 的领域定位必引；DOI 已更正为 10.1145/3415247。

---

# Deep Reading Report (English)

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | Robots in Groups and Teams: A Literature Review |
| Authors | Sarah Strohkorb Sebo (Yale University), Michael Stoll, Brian Scassellati (Yale University), Malte F. Jung (Cornell University) |
| Venue | CSCW '20 — Proceedings of the ACM on Human-Computer Interaction, Vol. 4, Issue CSCW2 |
| DOI | 10.1145/3415247 (verified via ACM DL, 2026-11-29; **corrects the earlier erroneous 10.1145/3415232**) |
| Venue rank | CCF-A (CSCW, PACM HCI) |
| Type | Systematic literature review |

## 2. Research Topic and Motivation

**The topic.** What roles do autonomous robots play when placed into **groups and teams** of people, and how do their actions influence not just individuals but the group's own dynamics?

**The motivation.** Through the late 2010s, HRI had accumulated hundreds of single-user studies, but robots were increasingly being placed where they must interact with *several people at once* — classrooms, care homes, workplaces, teams. Group settings introduce challenges dyadic work never faces: a robot's action influences **both the individual it targets and the interpersonal dynamics among everyone else**. The field lacked a map of this emerging area: no shared vocabulary of roles, no synthesis of what had been shown, and no articulated research agenda.

**The gap the paper fills.** Before this review, "group HRI" existed as a workshop topic and a loose set of studies (robot tutors, robot teammates, robot moderators) without a unifying frame. The review consolidates them into a *role-based taxonomy* and articulates what makes group HRI theoretically distinct — an infrastructure paper that later work, including ours, uses for positioning.

## 3. Research Questions / Scope

1. What unique roles can robots play in groups of people (as distinct from dyads)?
2. What effects of robot behavior on group dynamics have studies demonstrated?
3. What open challenges should define the next decade of group HRI?

## 4. Method (What Kind of Review This Is)

The review surveys the group-HRI literature across application domains (education, therapy, workplace, recreation) and organizes studies by **the role the robot performs** rather than by platform or application. Its analytical machinery comes from small-group research in social psychology — roles, norms, cohesion, participation structures — which is what allows it to speak to CSCW's audience: the argument is that group HRI is continuous with the CSCW tradition of studying how technologies reconfigure group work.

Three synthesis moves do the paper's main work:

1. **Role classification**: robots as facilitator, teammate, mediator, and peripheral/social actors — categories defined by *what the robot does to the group's interaction*, not by hardware.
2. **The dual-influence principle**: the review's central claim is that robots in groups exert **two simultaneous effects** — on the individual directly addressed, and on the group dynamics among the others. A robot prompting one child changes how the other children behave toward that child.
3. **Small causes, large effects**: across the collected studies, **small changes in a robot's nonverbal behavior and personality measurably shift group behavior** — gaze direction, seating, backchannels, and speaking style alter participation distribution, trust, and cohesion.

## 5. How the Argument Is Made

As a review, its argumentative currency is **coverage and convergence**, not new data:

- **Convergence across paradigms**: findings that a robot's subtle behavior reshapes group dynamics recur across different platforms (humanoids, telepresence, peripheral objects), tasks, and populations. When the same relational effect appears in dissimilar setups, the claim survives the "one weird robot" objection.
- **Grounding in group theory**: by mapping robotic interventions onto established group constructs (participation equality, trust, inclusion), the review makes robotic findings *legible* to social scientists — and thereby raises the bar for what future studies must measure.
- **Gap identification as agenda**: the review's contribution is also its enumeration of what the literature has *not* done — which is exactly where RFA locates itself.

## 6. Findings (condensed)

1. A role taxonomy for robots in groups, usable as a shared vocabulary.
2. Robots influence individuals and group dynamics **simultaneously** — the dual-influence principle.
3. Subtle nonverbal/personality variations have measurable group-level consequences.
4. The literature is rich on *what robots do* in groups and thin on *who controls what robots may do* — the normative/authority dimension is essentially absent.

## 7. Contributions

1. The field's standard citation for "what is group HRI."
2. A vocabulary (roles) and a theory hook (dual influence) that structured all later work.
3. A research agenda that implicitly contains RFA's question: the review catalogs robots *acting on* groups, not groups *governing* robots.

## 8. Critique, Limitations, and Open Questions

- **Snapshot vintage**: a 2020 review predates the LLM-agent wave; "robot facilitator" studies it covers (rule-scripted, WoZ-driven) understate what is now technically possible — which is both a limitation and RFA's opportunity.
- **Descriptive, not normative**: the taxonomy describes roles but says nothing about *how a role should be authorized, contested, or withdrawn*. Authority appears nowhere as a variable.
- **Venue breadth**: as a PACM CSCW review it foregrounds socially oriented work; strict robotics-venue group studies are out of its center of gravity.
- **Open question it leaves**: when a robot holds a facilitator role, *who is accountable for its interventions?* — the accountability thread later picked up by [P8] and central to RFA.

## 9. Relevance to the RFA Project (detailed mapping)

| RFA element | Grounded in this paper |
|---|---|
| Introduction's claim that "robots increasingly act in groups" | The review's core premise, with citable breadth |
| Related Work positioning: RFA as "facilitator role + negotiable authority" | The role taxonomy supplies the frame; RFA is declared a *new variant* of one role |
| The 8-outcome measurement design (individual + group outcomes) | The dual-influence principle — measuring only individual outcomes would be theoretically incomplete by this paper's standard |
| NAO behavior whitelist (neutral, minimal nonverbals) | "Small nonverbal changes have large group effects" — justification for constraining the robot's repertoire |
| The claim that authority is the missing variable | Finding 4 / the review's own gap enumeration — RFA's novelty statement cites this absence |

## 10. Differentiation and Citation Strategy

- **Cite as the first reference of the Group-HRI subsection** in Related Work; it anchors the field, then everything else positions against specific studies.
- **Cite in the Measurement/Design section** to justify group-level analysis units and the dual-outcome instrument battery.
- **Differentiation sentence**: *"Reviews of group HRI catalog the roles robots play in groups [P4] but treat the robot's authority as a fixed design decision; we contribute the missing normative layer — a protocol by which the group grants, challenges, and revokes that authority."*
- **Correction note for our own materials**: an earlier draft of our reading list miscited this paper's DOI as 10.1145/3415232; the verified DOI is 10.1145/3415247. Do not propagate the old value.

## Source Note

Compiled 2026-11-29 from the ACM DL verified abstract and publication record (role taxonomy, dual-influence claim, nonverbal-sensitivity claim), plus the standard group-HRI background. Specific reviewed-study counts and taxonomy labels must be verified against the full text before direct quotation.

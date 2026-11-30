# Deep Reading Report 04 · Robots in Groups and Teams: A Literature Review (CSCW '20)

> **中文速览**：群体 HRI 的系统性综述：103 篇论文 / 101 项研究，角色分类为 follower / peer / leader；微小非言语行为即可改变群体动态，机器人同时影响个体与人际互动（dual influence），并提出 Human-Robot Group IPO 框架。RFA 用它做领域定位与「同时测量个体和群体结果」的方法论依据；差异在于本综述把权威视为固定设计决定，而 RFA 研究其授予、挑战与撤销。

---

# Deep Reading Report (English)

## 1. Bibliographic Record

| Field | Value |
|---|---|
| Title | Robots in Groups and Teams: A Literature Review |
| Authors | Sarah Sebo (University of Chicago; Yale University), Brett Stoll (Cornell University), Brian Scassellati (Yale University), Malte F. Jung (Cornell University) |
| Venue | CSCW '20 — PACM HCI 4, CSCW2, Article 176, 36 pages (October 2020) |
| DOI | 10.1145/3415247 (verified via ACM DL and publisher PDF; **corrects the earlier erroneous 10.1145/3415232**) |
| Venue rank | CCF-A (CSCW, PACM HCI) |
| Type | Systematic literature review; corpus of 103 peer-reviewed papers containing 101 distinct human-subjects studies |
| Materials | Accessible publisher PDF recovered and text-extracted (`sebo_2.pdf`); the local `04.pdf` is corrupt |

A correction to our reading list: the byline is **Brett Stoll**, not "Michael Stoll," and Malte F. Jung is at Cornell. The paper's own reference format uses "Sarah Sebo," though earlier publications under "Sarah Strohkorb Sebo" are the same author.

## 2. Research Topic and Motivation

**The topic.** What roles do robots play when placed into **groups and teams** of people, and how do their actions influence not just individuals but the group's own dynamics? Notably, the authors define groups as "two or more individuals who are connected by and within social relationships," explicitly including dyads; teams are groups sharing goals, interdependent tasks, and social interaction. They do *not* assume the robot is a constituent member — the interest is in robots' impact on groups of people.

**Motivation.** Through the late 2010s HRI had accumulated hundreds of dyadic studies, but robots were increasingly placed where they must interact with several people at once: classrooms, care homes, workplaces, families. Groups possess emergent properties irreducible to aggregated individual behavior — collective intelligence, norms, conflict management, transactive memory, social identity. Transitioning from dyad to group is therefore "a fundamental change in complexity" that existing HRI theory and technical approaches do not capture.

**Why CSCW matters here.** CSCW began from the premise that technology should be studied in terms of groups, organizations, and communities. But its theories foreground time (synchronous/asynchronous) and place (face-to-face/electronic) and treat technology largely as tool or infrastructure — a lens that does not capture autonomous robots acting as peers or teammates. People respond distinctively to physically embodied agents: increased compliance, learning gains, and preference scores. A review was needed to map an emerging area that had existed as workshops and scattered studies without shared vocabulary.

**The gap filled.** Before this review, "group HRI" lacked a unifying frame. The paper consolidates the literature into a role-based taxonomy and articulates what makes group HRI theoretically distinct, providing an infrastructure paper that later work — including ours — uses for positioning.

## 3. Research Questions

1. How does a robot's behavior shape group dynamics and people's behavior within the group?
2. What are appropriate roles for robots in a variety of settings?
3. How does a robot's behavior affect how people in the group behave *toward one another*?

The third question is the paper's distinctive contribution: it directs attention beyond human-robot interaction to human-to-human interaction.

## 4. Study Design and Method

**Corpus construction.** An exhaustive search of top-tier HRI outlets — HRI (522 full papers), RO-MAN (approximately 3,000), IJSR (438), THRI (119) — plus Google Scholar searches for "robots in groups" and "robots in teams," publications of Robots in Groups Workshop attendees at CSCW 2017, citation chasing, and the authors' existing collection. Cutoff: April 2019. Title and abstract screening left 197 papers; full reading left **103 papers containing 101 studies**. The first two authors agreed on inclusion.

**Inclusion criteria.** (1) at least one physically embodied robot; (2) at least two locally co-present people interacting with it simultaneously; (3) the robot autonomous or perceived as autonomous; (4) the study addresses group-level phenomena and contributes directly to understanding robot influence on groups. Excluded: one person with multiple robots, telepresence and mobile presence systems, remote-controlled rovers/drones/surgical robots, and technical papers on multi-person sensing without demonstrated group influence.

**Coding scheme.** Each study was annotated for robot type, head-and-eyes presence, control method (WoZ vs autonomous), role (leader, peer, follower), and behaviors examined (locomotion, gaze, gestures, content delivery, personality, emotion); for the group: composition, size, and type (intimacy, task, loose association, after Lickel et al. [109]); for the setup: country, setting, design type, number of conditions, groups, participants, and sessions.

**Descriptive profile.** 82% of studies were experimental; groups per between-subjects condition ranged from 1 to 373 with a median of 12. Most came from the US, Japan, and Europe. The paper reports 79% of experimental studies used a single session in Section 2 and 75% in Section 4.3 — an internal discrepancy worth flagging if we quote it. A majority (57.4%) were field studies, against 16.7% field studies among HRI 2018 full papers. 83% of robots had a head and eyes; 67.8% were fully autonomous and 32.2% wizarded; Robovie appeared in 16% and Nao in 15% of studies.

**Synthesis moves.** Three moves do the work: (i) **role classification** — follower (reacts to initiatives, follows instructions, performs service tasks), peer (positioned like a human in initiating and driving interaction), leader (initiates, guides, facilitates); (ii) **the dual-influence principle** — robots act on the addressed individual and on the interpersonal dynamics among others; (iii) **small causes, large effects** — subtle nonverbal and personality variations measurably shift group behavior.

**The framework.** Two syntheses are offered. Figure 7 arranges three factors — descriptive characteristics, robot behavior, and interaction context — as inputs to group behavior, split into human-robot and human-to-human interactions. Figure 8 proposes a **Human-Robot Group IPO Framework** adapted from McGrath [119] and Hackman and Morris [64]: input factors (individual, robot, group, environment) affect group outcomes *through* the mediator of interaction process, over time from t1 to t2. This is the paper's main theoretical instrument.

## 5. How the Argument Is Made

As a review, its currency is **coverage and convergence**, not new data.

**Convergence across paradigms.** Findings that subtle robot behavior reshapes group dynamics recur across different platforms, tasks, and populations. When the same relational effect appears in dissimilar setups, the claim survives the "one weird robot" objection. The corpus is broad enough — 101 studies, both lab and field — that the claim rests on accumulation rather than a single demonstration.

**Grounding in group theory.** By mapping robot interventions onto established constructs — participation equality, cohesion, trust, conflict, sociometric structure — the review makes robotic findings legible to social scientists and raises the bar for what future studies must measure. The IPO framework does this formally.

**Dyad-to-group contrast as a rhetorical hinge.** Section 1.1 marshals four differences: groups are more likely to engage robots (students three times more likely to let a robot through a restricted dormitory door when in a group [18]); groups show intergroup bias and competitive or abusive behavior toward robots [24, 52, 17, 20, 143]; groups pay less attention to robots, with worse learning recall in trios [100, 101]; and internal states are expressed differently, so disengagement classifiers trained on individuals degrade in groups [102]. Together these make the case that dyadic findings cannot simply be scaled up.

**Gap identification as agenda.** The review's contribution is also its enumeration of what the literature has *not* done: multiple robots, long-term interaction, better group-level measures, non-anthropomorphic platforms. That is where RFA locates itself.

## 6. Findings

**1. A role taxonomy for robots in groups.** Follower, peer, and leader — defined by what the robot does to the interaction rather than by hardware. Structure shapes role: leader robots dominate repetitive information delivery (museums, malls, tutoring); peer robots appear in companionship and learning; follower robots are preferred where mistakes are costly (hospitals, manufacturing, homes). In field settings peer roles are the least common (25.9%) versus 46.7% in the lab, a gap the authors attribute to the difficulty of equipping a peer with relationship modeling, addressee selection, and multi-person effect prediction.

**2. Dual influence: robots affect individuals and human-to-human relations.** Robots increased verbal interaction among older adults in care facilities [139, 177], supported intergenerational dialogue [77, 158], and improved social engagement for children with ASD [145, 88, 196]. They mediated resource conflicts among children [149] and, in a team conflict after a hostile remark, made the conflict more salient and forced engagement [81]. A robot moderator shifted cohesion in a three-person game [157]; a task-focused versus relationship-focused question changed performance versus perceived performance in child pairs [163]; and the authors' own "ripple effect" study showed that a robot's verbal vulnerability increased vulnerability among human group members [164].

**3. Small nonverbal changes have large group effects.** Groups readily recognize robot gaze [72] and read its chosen target [89]; gaze combined with smiles and pauses influences turn-taking [160, 161] and shapes conversational roles [128]. Proxemics matter: bystander groups were larger and more engaged when a mall robot walked backward facing them [154], and body position plus gaze toward groups increased feelings of inclusion in brainstorming [179]. Gesture studies show sensitivity to social appropriateness of pointing [110] and that organic, interruptible gestures increase both number of interactants and interaction length [91]. Verbally, group-based emotion expressions were rated more likable and trustworthy than individual-based ones [31].

**4. Authority appears as a topic but not as governance.** Lab studies of task groups have examined conflict resolution, moderation, synchronization, and **distribution of decision-making authority** [57]. What the review does *not* treat is the robot's own authority as a negotiable variable: role is coded as a fixed descriptive property, and no lifecycle of granting, challenging, pausing, or revoking appears. This is the precise sense in which the normative layer is missing — not that authority is absent from group HRI, but that no one asks who authorizes the robot's facilitation.

**5. Methods are dominated by short, single-session, anthropomorphic setups.** Most studies use one session; the review calls for long-term, multi-session work and more rigorous group-level measures — e.g., a robot observing cohesion in real time rather than relying on infrequent questionnaires. It also calls for work with non-anthropomorphic robots such as Micbot [176] and Kip [68], since moral reasoning about robots differs by anthropomorphism [112, 113].

**6. Design implications point to group affordances.** Beyond adapting sensing models to group behavior [102], robots can exploit leadership structure [95] and strategic network position [156] to influence collective performance — an early recognition that group structure is a resource.

## 7. Contributions

1. The field's standard citation for "what is group HRI," with a corpus and coded descriptive profile rather than impressionistic surveying.
2. A vocabulary (roles) and two theoretical hooks (dual influence, the IPO framework) that structured subsequent work.
3. A research agenda that implicitly contains RFA's question: the review catalogs robots *acting on* groups, not groups *governing* robots.

## 8. Critique, Limitations, and Open Questions

- **Snapshot vintage.** A 2020 review with an April 2019 cutoff predates the LLM-agent wave; its "robot facilitator" studies are rule-scripted or wizarded, understating what is now possible — both a limitation and our opportunity.
- **Descriptive, not normative.** The taxonomy describes roles but says nothing about how a role should be authorized, contested, or withdrawn. Authority over the robot is not a variable in the IPO framework.
- **Venue gravity.** As a PACM CSCW review it foregrounds socially oriented work; strict robotics-venue group studies sit at its margins, and the Google Scholar net is bounded by the authors' workshop network.
- **Self-reported discrepancy.** Single-session prevalence is given as 79% and 75% in different sections; quote carefully.
- **Anthropomorphic bias.** With Robovie in 16% and Nao in 15% of studies and 83% of robots having head and eyes, findings may not transfer to peripheral or non-humanoid forms — directly relevant to whether gaze-based refusal can be assumed.
- **Open accountability question.** When a robot holds a facilitator role, who is answerable for its interventions? The review does not ask; later work and RFA must.

## 9. Relevance to the RFA Project

| RFA element | Grounded in this paper |
|---|---|
| Introduction claim that robots increasingly act in groups | The review's core premise, with citable breadth and a coded corpus |
| Positioning RFA as "facilitator role + negotiable authority" | The role taxonomy supplies the frame; RFA is declared a new variant of the leader/facilitator role |
| Eight-outcome measurement battery (individual + group) | The dual-influence principle and the IPO output column — individual-only measurement is theoretically incomplete |
| Neutral, minimal nonverbal behavior whitelist | "Small nonverbal changes have large group effects" justifies constraining the robot's repertoire |
| Claim that authority is the missing normative layer | The review's own scope boundary: role is fixed, not governed |
| Three-channel event logging | IPO's process mediator: if process drives outcomes, process must be observable |

**Positioning.** Cite this paper first in the Group-HRI subsection, then differentiate specific studies against it. It supplies the field-level premise, not the specific claim.

**Measurement.** The dual-influence principle is our methodological warrant for measuring both individual outcomes (freedom to refuse, unwanted exposure) and group outcomes (coordination cost, participation Gini, decision quality). Had we measured only individual comfort, a CSCW reviewer could object that we had missed the paper's central lesson: the robot acts on the relation between people.

**Novelty statement.** The honest formulation is that the review *codes* decision-making authority as a topic within task groups but never treats the robot's own role as governable. RFA adds that layer.

## 10. Differentiation and Citation Strategy

- **Related Work, Group-HRI subsection:** cite as the first anchor, then position our system as a facilitator variant.
- **Measurement/Design section:** cite to justify group-level units and the dual-outcome battery.
- **Differentiation sentence:** *"Reviews of group HRI catalog the roles robots play in groups [P4] but treat the robot's authority as a fixed design decision; we contribute the missing normative layer — a protocol by which the group grants, challenges, and revokes that authority."*
- **Correction note:** an earlier draft of our reading list miscited the DOI as 10.1145/3415232; the verified DOI is 10.1145/3415247. Do not propagate the old value.
- **Honest boundary:** the review is a secondary source. Claims about specific effects must cite its primary studies, not the review alone.

## 11. What a Careful Reader Should Take Away

**Groups are not scaled-up dyads.** The four differences in Section 1.1 — engagement, intergroup bias, divided attention, and externalized mental states — are a durable warning against importing dyadic HRI findings into multi-party settings without re-testing them.

**The unit of analysis is the relation.** The dual-influence principle and the human-to-human column of Figure 7 mean a robot's effect is not fully described by what it does to its addressee. Every one of our interventions must be evaluated for its side effects on the other members, which is why RFA measures participation distribution alongside individual comfort.

**Small behaviors are not small.** Gaze, body orientation, gesture timing, and emotion style measurably reorganize participation. For us this cuts two ways: it justifies a restricted behavior whitelist, but it also means our "silent refusal" must be engineered carefully — a head turn is never merely decorative.

**What RFA adds.** The review's IPO framework treats the robot as an input and interaction as a mediator, but never asks who may change the input. Our contribution is to make authority a runtime state rather than a design constant — a governance layer on top of the machinery this paper maps.

## 12. Source Note

The local `04.pdf` is corrupt. Sources used: the accessible publisher PDF recovered from `scazlab.yale.edu` and text-extracted for this report; the ACM DL bibliographic record; the existing report in this directory. Corpus size, thresholds, role definitions, percentages, and study citations above are taken from the recovered full text. The one internal discrepancy (79% vs 75% single-session) is the authors' own and is flagged rather than silently resolved. No specific figures were invented.

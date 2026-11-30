# 综合解读矩阵 · 10 篇 CCF-A 论文 × RFA 研究缺口

> 生成日期：2026-11-29 · 数据源：`data/papers_ccfa_top10.json` · 逐篇精读：`analysis/01`–`10`
> **更新（2026-11-30）**：10 篇精读已升级为英文深度报告（每篇 ~3 页 / 1400+ 词），覆盖：bibliographic record、research topic & motivation、RQs、study design、**how the argument is made（论证方法）**、findings、critique、RFA mapping、citation strategy。每篇末尾附 Source Note 标注信息来源等级。

## 1. 10 篇一览（按与 RFA 相关度）

| # | 论文 | venue | NAO | 关键词 | RFA 角色 |
|---|---|---|---|---|---|
| 1 | Why That Nao? | CHI'16 | ✅ | 话轮转换 / TRP | 干预时机理论 |
| 2 | Observe, Ask, Intervene | CHI'25 | — | ask-before-intervene | 授权门控最近先例 |
| 3 | WhatsAPP Deliberation | CSCW'24 | — | 匿名 / privacy vs group | 匿名拒绝正当性 |
| 4 | Robots in Groups and Teams | CSCW'20 | — | 角色分类 / 双重影响 | 领域定位必引 |
| 5 | Robot-Initiated Touch | UIST'26 | ✅ | elicitation / 设计空间 | UIST 结构模板 |
| 6 | ChatMuse | UIST'26 | — | proactive / 群体对话 | UIST 赛道背书 |
| 7 | MirrorBot | CHI'26 | — | withdraw / consent / alternatives | Design implications 必引 |
| 8 | Dittos | CSCW'24 | — | 委托 / 问责 | 授权可撤回论据 |
| 9 | Embodied Geometric Reasoning | CHI'22 | ✅ | 手势收益边界 | NAO 行为克制依据 |
| 10 | Affective & Cognitive Feedback | CHI'26 | ✅ | 4×2 / 团队期待 | 实验方法范本 |

## 2. 主题聚类（这 10 篇在讨论什么）

**聚类 A — 干预的时机与形式**（#1, #6, #9, #10）
机器人何时、以何种行为介入。共识：介入形式要克制、要落在对话结构允许的位置；主观收益与客观效果可能背离。

**聚类 B — 干预的许可**（#2, #8）
agent 行动前需要某种许可。Houtti 是「先问再做」的静态偏好；Leong 是「一次性委托 + 问责」。**都没有把许可做成运行时可撤销的动态权利。**

**聚类 C — 匿名与隐私**（#3, #7）
群体情境中，成员需要匿名/同意/替代选项才愿意参与。Agarwal 点出「privacy vs group dynamics」张力；Guo 点出「知道何时退出」。**都没有把匿名做成针对机器人关注的个体拒绝界面。**

**聚类 D — 领域框架与方法**（#4, #5）
角色分类综述与 UIST  elicitation 范式——提供定位与结构模板。

## 3. 研究缺口（Gap Analysis）——RFA 的位置

把 B、C 两聚类交叉，得到一个**无人占据的格子**：

| 已有研究做了 | 已有研究没做 |
|---|---|
| 干预前「询问」(Houtti) | 询问后**可撤回、可挑战、可恢复**的动态协议 |
| 授权是「一次性委托」(Leong) | 群体**持续可协商**的共同授权 |
| 匿名让成员敢发言 (Agarwal) | 匿名作为**拒绝机器人关注的硬门** |
| 机器人「知道何时退出」(Guo) | 退出权**由成员掌握**且撤销后禁止自动恢复 |
| 具身 gaze / 点名 (MirrorBot, Pelikan) | 把 gaze/点名置于**权限门控**之下 |

**一句话 gap**：现有 CCF-A 研究把机器人干预当作「设计者预设的静态行为」，RFA 把它重新定义为「群体可授予、可挑战、可撤销，且个体可匿名否决的动态权威」。

## 4. 由 gap 导出的 RFA 研究问题（RQ）

- **RQ1**：与主运动员预设、无协议的机器人相比，可撤销权威协议是否提升成员的「拒绝自由」并降低「非自愿公开曝光」？
- **RQ2**：匿名拒绝界面是否降低个体拒绝的心理与社会成本（相比公开拒绝）？
- **RQ3**：可撤销协议是否引入更高的协调成本，以及这种成本是否被参与质量提升所抵消？

## 5. 10 篇如何映射到论文各章节

| 论文章节 | 引用哪篇 |
|---|---|
| Introduction（机器人干预的会话困难） | #1 Pelikan |
| Related Work – Group HRI | #4 Strohkorb Sebo |
| Related Work – Agent 干预与许可 | #2 Houtti, #8 Leong |
| Related Work – 匿名与同意 | #3 Agarwal, #7 Guo |
| Formative Study / 设计空间方法 | #5 Jin, #6 Zhou |
| System Design（行为克制） | #9 Michaelis, #10 Kim |
| Design Implications | #7 Guo（withdraw/consent/alternatives） |

## 6. 诚信约束（重申）

- 本库只做**论文精读与实验设计**；不得把模拟数据当作真实结果投稿。
- 全部 10 篇的 DOI 已核实，但作者全名/页码以 ACM DL 正式版为准，投稿前再核对一次。

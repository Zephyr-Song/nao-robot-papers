# NAO Robot × CCF-A 精选论文库（Top 10）

> 面向 **Revocable Facilitation Authority (RFA)** 项目，目标投稿 **UIST 2027**。
> 配套研究仓库：[Zephyr-Song/revocable-facilitation](https://github.com/Zephyr-Song/revocable-facilitation)
> 逐篇深度解读：[analysis/](analysis/) · 精选数据：[data/papers_ccfa_top10.json](data/papers_ccfa_top10.json)

## 收录标准（2026-11-29 收紧）

此前用 Semantic Scholar 采集的 3218 篇原始命中、199 篇 core 集已**全部删除**——它们混入大量 HRI / IROS / RO-MAN / THRI / Frontiers 等非 CCF-A 论文，与 UIST 2027 目标不匹配。

现在只保留 **10 篇**，满足两条硬标准：

1. **必须是 CCF-A 会议论文**：CHI / CSCW / UIST（PACM HCI 的 CSCW 专刊计入 CSCW）；
2. **必须与本研究强相关**：NAO 平台直接相关，或命中「机器人在群体中的干预 / 授权 / 匿名 / 关注管理」主题。

所有 DOI 已通过 ACM Digital Library 核实。被引数不再作为筛选依据。

---

## 一、Top 10 一览表

| # | 会议 | 年份 | NAO | 与 RFA | 论文 | 一句话价值 |
|---|---|---|---|---|---|---|
| 1 | CHI | 2016 | ✅ | core | [Why That Nao?](#1) | NAO 话轮转换：干预必须落在转换相关位置 |
| 2 | CHI | 2025 | — | core | [Observe, Ask, Intervene](#2) | 干预前先询问：与 RFA 授权门控同构的最近先例 |
| 3 | CSCW | 2024 | — | core | [Conversational Agents…WhatsApp](#3) | 群体审议中「需要匿名」的直接 CCF-A 证据 |
| 4 | CSCW | 2020 | — | core | [Robots in Groups and Teams](#4) | 群体 HRI 角色分类综述，定位必引 |
| 5 | UIST | 2026 | ✅ | high | [Eliciting Empathetic…Touch](#5) | UIST 结构模板：设计空间 → WoZ 验证 |
| 6 | UIST | 2026 | — | high | [ChatMuse](#6) | 主动式 AI 支持群体对话，UIST 认可方向 |
| 7 | CHI | 2026 | — | high | [When We're Looking at the Robot](#7) | 机器人调解社交须「知道何时退出」+ consent |
| 8 | CSCW | 2024 | — | high | [Dittos](#8) | 授权代表与问责：授权必须可撤回 |
| 9 | CHI | 2022 | ✅ | medium | [Embodied Geometric Reasoning](#9) | NAO 手势收益有边界，支撑行为白名单 |
| 10 | CHI | 2026 | ✅ | medium | [Affective and Cognitive Feedback](#10) | NAO 真机 4×2 混合设计，方法参照 |

---

## 二、逐篇精读索引

完整精读见 [`analysis/`](analysis/)，每篇按统一结构：出处 → RQ → 方法 → 发现 → 对 RFA 的价值 → 差异点。

### <a id="1"></a>1. Pelikan & Broth, CHI '16 — Why That Nao?

- **DOI**：[10.1145/2858036.2858478](https://doi.org/10.1145/2858036.2858478) · CHI '16, pp. 4921–4932
- **RQ**：人类如何适应常规人形机器人进行话轮转换？
- **方法**：NAO 猜谜游戏的多模态会话分析（EMCA）。
- **发现**：被试快速适配话轮设计，但话轮协调全程困难（重叠、长沉默）；提出两条编程策略——在转换相关位置保持可接收、让言语行动条件性地要求回应。
- **🎯 对 RFA**：named prompt 必须设计成「如果你愿意…」的条件性邀请；干预必须落在话轮转换间隙。
- **差异**：只研究话轮结构，不研究「谁授权机器人插话」，无个体拒绝。

### <a id="2"></a>2. Houtti et al., CHI '25 — Observe, Ask, Intervene

- **DOI**：[10.1145/3706598.3713838](https://doi.org/10.1145/3706598.3713838) · CHI '25, Article 709
- **RQ**：如何设计 AI agent 改善会议包容性？
- **方法**：9 场 ideation → virtual co-host 原型 → 形成性实验（n=68，12 组，18 访谈）。
- **发现**：参与者偏好「先问再干预」的 OAI 框架胜过完全自主干预；但会合理化掉 agent 的批评。
- **🎯 对 RFA**：与授权门控同构的最近先例。RFA 把 OAI 的「ask」升级为可撤销、可个体否决的确定性权限协议。
- **差异**：授权是静态设计偏好，不是运行时可撤销的权利；无匿名拒绝、无挑战/恢复、无实体 gaze。

### <a id="3"></a>3. Agarwal et al., CSCW '24 — Conversational Agents to Facilitate Deliberation

- **DOI**：[10.1145/3687030](https://doi.org/10.1145/3687030) · PACM HCI 8(CSCW2), Article 491
- **RQ**：对话 agent 能否促进 WhatsApp 群对有害内容的审议？
- **方法**：21 名用户访谈 + design probe。
- **发现**：参与者明确表达「需要匿名」；欣赏 agent 中立性；点出「隐私 vs 群体动态」张力。
- **🎯 对 RFA**：匿名拒绝界面的 CCF-A 理论正当性；「privacy vs group dynamics」正是 RFA 的核心 RQ。
- **差异**：纯文本群聊、无具身机器人；匿名是总体设计而非针对机器人关注的个体拒绝权。

### <a id="4"></a>4. Strohkorb Sebo et al., CSCW '20 — Robots in Groups and Teams

- **DOI**：[10.1145/3415247](https://doi.org/10.1145/3415247) · PACM HCI 4(CSCW2)
- **类型**：群体 HRI 系统性文献综述。
- **发现**：界定机器人角色分类；非言语行为/人格的微小变化显著影响群体行为。
- **🎯 对 RFA**：Related Work 定位必引。**注意：旧 README 误写为 10.1145/3415232，已更正。**
- **差异**：描述性角色分类，无规范性授权模型。

### <a id="5"></a>5. Jin et al., UIST '26 — Eliciting Empathetic Expression Through Robot-Initiated Touch

- **DOI**：[10.1145/3830398.3830695](https://doi.org/10.1145/3830398.3830695) · UIST '26
- **方法**：pilot 筛选形态 → elicitation（4 情绪，产出 24 种触摸手势）→ 虚拟环境 WoZ。NAO 出现在偏好手势中。
- **🎯 对 RFA**：**UIST 路线结构模板**——先产出可命名设计工件，再用户研究验证。
- **差异**：关心主动亲密接触，不关心公共关注分配/拒绝权；虚拟验证非真机。

### <a id="6"></a>6. Zhou et al., UIST '26 — ChatMuse

- **DOI**：[10.1145/3830398.3830487](https://doi.org/10.1145/3830398.3830487) · UIST '26, Article 122
- **方法**：MR 主动式辅助 agent；within-subject + focus groups（6 组，N=18）。
- **发现**：7 项关键收益；信息面板置于对话者头顶上方不遮挡面部。
- **🎯 对 RFA**：证明 proactive agent 支持群体对话是 UIST 认可方向。RFA 差异：干预对象从「被支持的个体」变为「群体的关注分配权」，用实体机器人而非 MR 头显。
- **差异**：单向 assistive，无群体协商、无拒绝/撤销。

### <a id="7"></a>7. Guo et al., CHI '26 — "When We're Looking at the Robot, We See Each Other"

- **DOI**：[10.1145/3772318.3791832](https://doi.org/10.1145/3772318.3791832) · CHI '26, Article 1291
- **方法**：MirrorBot（带自适应镜面移动机器人）vs 纯镜面 vs 混合 vs 对照；4 条件 + 访谈。
- **发现**：机器人微妙重定向目光促进陌生人眼神接触；明确设计含义「Knowing When to Withdraw」「Facilitating Rather Than Performing」；玩味互动需要 framing、consent、alternatives。
- **🎯 对 RFA**：CHI '26 最近邻，直接呼应 RFA 的「拒绝后静默低头、群体不可见」与撤回权。Design implications 必引。
- **差异**：公共破冰场景，consent 是事前 framing 而非运行中可撤销权利；无匿名拒绝界面。

### <a id="8"></a>8. Leong et al., CSCW '24 — Dittos

- **DOI**：[10.1145/3687033](https://doi.org/10.1145/3687033) · PACM HCI 8(CSCW2), Article 494
- **方法**：焦点小组（n=24）+ WoZ（10 组，n=39），对比 Ditto / Delegate。
- **发现**：识别代表參会的场合与社会可接受性；暴露社交礼仪、职业声誉、问责风险。
- **🎯 对 RFA**：支撑「agent 权威来自委托且伴随问责 → 授权必须可撤回」。
- **差异**：一次性委托，非会议中持续可协商的权限；无群体共同授权、无匿名拒绝。

### <a id="9"></a>9. Michaelis & Di Canio, CHI '22 — Embodied Geometric Reasoning with a Robot

- **DOI**：[10.1145/3491102.3517556](https://doi.org/10.1145/3491102.3517556) · CHI '22
- **方法**：NAO 动态手势 vs 节拍手势，学生几何推理。
- **发现**：具身手势提升学习感知但未提升推理正确率。
- **🎯 对 RFA**：NAO 具身行为收益有边界 → 支撑行为白名单（仅 TTS + 中性注视）的克制设计。
- **差异**：一对一教育，无关注分配/权限。

### <a id="10"></a>10. Kim et al., CHI '26 — Affective and Cognitive Feedback from a Robot

- **DOI**：[10.1145/3772318.3791738](https://doi.org/10.1145/3772318.3791738) · CHI '26, Article 819
- **方法**：4×2 混合设计（N=60），NAO vs 人类协作者 × 四类反馈，积木协作任务。
- **发现**：情感/认知反馈均改善协作；模式在人机与人人中一致。
- **🎯 对 RFA**：NAO 真机实验与统计写作的方法参照；提示机器人反馈需作为控制变量。
- **差异**：一对一协作，无群体协商/授权/拒绝。

---

## 三、10 篇 → RFA 需求映射

| RFA 设计需求 | 支撑论文 |
|---|---|
| 干预落在话轮转换相关位置 | #1 Pelikan CHI'16 |
| 干预前授权（ask before intervene） | #2 Houtti CHI'25, #8 Leong CSCW'24 |
| 匿名拒绝的理论正当性 | #3 Agarwal CSCW'24 |
| 机器人角色与权力来源定位 | #4 Strohkorb Sebo CSCSW'20 |
| UIST 结构模板（工件 → 验证） | #5 Jin UIST'26, #6 Zhou UIST'26 |
| 拒绝后退出 / consent / alternatives | #7 Guo CHI'26 |
| NAO 行为克制的依据 | #9 Michaelis CHI'22, #10 Kim CHI'26 |

---

## 维护

- 新条目必须通过两条硬标准（CCF-A + 强相关），并附 DOI、精读链接、差异点。
- BibTeX 见 [`refs.bib`](refs.bib)。
- 逐篇精读与 10 篇综合矩阵见 [`analysis/`](analysis/)。

# NAO Robot 论文库 — CCF A 类精选与机器人主持研究

> **配套研究项目**：[Zephyr-Song/revocable-facilitation](https://github.com/Zephyr-Song/revocable-facilitation) — 本论文库中的论文已按 RFA 项目需求做深度精读与需求映射（见项目仓库 `01-reading/` 与第六节映射表）。

面向 **Revocable Facilitation Authority（RFA）** 项目（目标：UIST 2027）的精选论文库。
收录标准：

1. **NAO 机器人**直接参与的实证研究（优先）；
2. **机器人主持 / 群体引导 / 会话管理**相关研究（即使平台不是 NAO）；
3. 优先 CCF A 类会议（CHI / UIST / CSCW），其次 CCF B、CORE A 与高相关会议；
4. 含公开代码 / 数据集的工作单独标注。

> 等级标注以 CCF 推荐目录为准，建议投稿前自行核对最新版目录。
> 带 🎯 的条目与 RFA 项目（可撤销促进权威 / 匿名拒绝界面）直接相关。

---

## 一、CCF A 类会议与期刊

### CHI

- **[CHI '16] Why That Nao? How Humans Adapt to a Conventional Humanoid Robot in Taking Turns-at-Talk**
  Pelikan & Broth · [DOI](https://doi.org/10.1145/2858036.2858478)
  多模态会话分析经典（被引 180+）：人类如何适应 NAO 的有限感知能力进行话轮转换。对 RFA 的启示：**干预时机的"可接入性"设计**必须考虑话轮转换的自然间隙。🎯

- **[CHI '22] Embodied Geometric Reasoning with a Robot: The Impact of Robot Gestures on Student Reasoning about Geometrical Conjectures**
  Michaelis & Di Canio · [DOI](https://doi.org/10.1145/3491102.3517556)
  NAO 动态手势 vs 节拍手势：具身手势提升学习感知但未提升推理正确率。启示：机器人非言语行为的收益存在边界。🎯

### CSCW（PACM HCI）

- **[CSCW '20] Robots in Groups and Teams: History and Future Directions of Group HRI**
  Strohkorb Sebo, Stoll, Scassellati & Jung · [DOI](https://doi.org/10.1145/3415232)（待核对）
  Group HRI 领域奠基性综述：界定"机器人在群体中的角色"分类。RFA 相关工作的定位必引。🎯

- **[CSCW '13] PARO Robot Affects Diverse Interaction Modalities in Group Sensory Therapy for Older Adults with Dementia**
  Šabanović, Bennett, Chang & Huber · [DOI](https://doi.org/10.1145/2493432)（待核对）
  CSCW 早期群体机器人实证：一个机器人如何改变群体交互模态。

### UIST

- **[UIST '26] Eliciting Empathetic Expression Through Robot-Initiated Touch in Companion Scenarios**
  Jin, Wang, Yang, Ma et al. · [DOI](https://doi.org/10.1145/3830398.3830695)
  UIST 机器人研究范式样本：elicitation study 产出 24 种触摸手势设计空间 → WoZ 验证。NAO 出现于陪伴形态之一。**这是 RFA 走 UIST 路线的结构模板**。🎯

### UbiComp / 其他 A 类期刊

- **[THRI 2026] Amplifying the Good, Muting the Bad: A Social Amplifier Model of Embodied Role Adaptation in Human-Robot Interaction**
  Liu & Rau（清华大学）· ACM Trans. on Human-Robot Interaction
  NAO 在模糊视频判别任务中动态切换角色；64 人被试内设计、512 次交互。**中国机构的群体 NAO 实证标杆**。🎯

---

## 二、机器人主持与群体引导（跨会议核心线）

- **[HRI '26] Opportunities to Talk, Negotiate, and Laugh: Robot Behaviors That Shape Repeated Interactions in Groups of Older Adults**
  Gillet, Zhang, McMillan, Salomons & Leite · [PDF](https://sarahgillet.com/assets/pdf/full_paper_id_p9450.pdf)
  Furhat 引导者 + Misty 猜词者的双机器人设计；34 名老人、3 次重复交互；EMCA 混合分析。**引导者机器人 gaze + 言语支持的行为学**，与 RFA 的干预方式高度同构。🎯

- **[ROMAN '24] Let's Move On: Topic Change in Robot-Facilitated Group Discussions**
  Hadjiantonis, Gillet, Vázquez, Leite & Dogan · [arXiv](https://arxiv.org/abs/2504.02123) · [数据集](https://github.com/ghadj/topic-change-robot-discussions-data-2024) 📦
  ML + 声学/体态特征预测话题切换时机，优于规则法；声学特征单独即可。**RFA 干预时机模块的现成 baseline + 公开数据集**。🎯

- **[ICMI '19] A Multimodal Robot-Driven Meeting Facilitation System for Group Decision-Making Sessions**
  Shamekhi & Bickmore（Northeastern）· [DOI](https://doi.org/10.1145/3340555.3353756)
  20 组（N=40）组间实验：机器人会议引导者执行议程/时间/参与平衡。**最早的机器人引导者系统化实证之一**。🎯

- **[HAI '23] Co-Designing with a Social Robot Facilitator: Effects of Robot Mood Expression on Human Group Dynamics**
  de Rooij, van den Broek, Bouw & de Wit · [DOI](https://doi.org/10.1145/3623809.3623820) · [补充材料](https://dl.acm.org/doi/10.1145/3623809.3623820) 📦
  N=98：机器人情绪表达通过感知效价影响群体合作与冲突。**附带完整的机器人引导协议，可借鉴到 RFA 的干预协议设计**。🎯

- **[Front. Robot. AI 2021] Brainstorming With a Social Robot Facilitator: Better Than Human Facilitation Due to Reduced Evaluation Apprehension?**
  Geerts, de Wit & de Rooij · [链接](https://doi.org/10.3389/frobt.2021.736483)（待核对）
  机器人引导头脑风暴：评价忧虑降低假说。RFA 的"降低发言门槛"叙事的直接前作。🎯

- **[HRI '17] Robot Moderation of a Collaborative Game: Towards Socially Assistive Robotics in Group Interactions**
  Short & Matarić · 机器人主持协作游戏的早期工作。🎯

- **[HRI '16] Improving Human-Human Collaboration Between Children with a Social Robot**
  Strohkorb, Fukuto, Warren, Taylor, Berry & Scassellati · 机器人引导儿童协作。

- **[CSCW '19] Micbot: A Peripheral Robotic Object to Shape Conversational Dynamics and Team Performance**
  Tennent, Shen & Jung · [DOI](https://doi.org/10.1145/3359170)（待核对）
  外周机器人物件调节会话动态——RFA"低侵入干预"设计的对照视角。🎯

---

## 三、IROS / Humanoids / ICCV：LLM 与 NAO（含开源代码）

- **[IROS '24] To Help or Not to Help: LLM-based Attentive Support for Human-Robot Group Interactions**
  Tanneberg et al.（Honda Research Institute Europe）· [arXiv](https://arxiv.org/abs/2403.12533) · [代码](https://github.com/HRI-EU/AttentiveSupport) 📦
  "何时出手 / 何时沉默"的 LLM 函数调用架构（物理辅助场景）。**RFA 的指定复现起点**。🎯

- **[ICCVW '25] LLMs as NAO Robot 3D Motion Planners**
  Catalini, Salici et al.（Univ. of Modena）· [IEEE](https://ieeexplore.ieee.org/document/11375710) · [代码](https://github.com/iot-unimore/llm-nao-motion) 📦
  七个 LLM 零/单样本生成 NAO 3D 关节角序列；50+ 人盲测。LLM 生成动作可行性的实证。

- **[Humanoids 2024] Real-Time Imitation of Human Head Motions, Blinks and Emotions by NAO Robot: A Closed-Loop Approach**
  Rayati et al. · [代码](https://github.com/dingdingding60/Humanoids2024HRI) 📦
  NAO 闭环模仿人类头部运动 / 眨眼 / 情绪，群体对话中的主动发言人跟踪。

---

## 四、中国机构研究（NAO 实证）

- **[THRI 2026] Amplifying the Good, Muting the Bad**（见第一节）— 清华 Rau 组，NAO 角色自适应。🎯
- **[CCD 2018] Which Country Are You from? A Cross-Cultural Study on Greeting Interaction Design for Social Robots**
  Shidujaman & Mi（清华美院 X-Studio）· [Springer](https://doi.org/10.1007/978-3-319-92141-9_28)
  NAO 亚洲跨文化问候手势设计；20 名四国被试。
- **[HCII 2024] Playing Games with NAO: Gamified Training for Mild Cognitive Impairment with Socially Assisted Robots**
  Dou & Yan · [DOI](https://doi.org/10.1007/978-3-031-76818-7_1)
  NAO 游戏化认知训练干预 MCI 老年人。
- 浙江大学 Zhai 组：教师对社交机器人的接受度系列研究（2024/2025，期刊）。

---

## 五、综述与领域地图

- **[Front. Robot. AI 2021] 10 Years of Human-NAO Interaction Research: A Scoping Review**
  Amirova et al. · [DOI](https://doi.org/10.3389/frobt.2021.744526)
  2010–2020 约 300 篇 NAO 研究系统梳理：教育 / 医疗 / 社交 / 自主程度。**入领域必读第一篇**。
- **[2025] The NAO Robot in Healthcare and Education: A Scoping Review** · [DOI](https://doi.org/10.3233/SHTI250115)
- **[DIS '26] Who Owns the Robot Matters: How Robot Ownership Shapes Belonging and Social Roles in Human Groups**
  Pham, Dörrenbächer, Weisswange & Hassenzahl · [DOI](https://doi.org/10.1145/3800645.3812876) · Best Paper Honorable Mention
  n=225：所有权框架重塑群体中的权力与信任感知。**RFA"集体授权"设计正当性的直接证据**。注意：这是实证 vignette 研究，引用时勿写成 review。🎯

---

## 六、与 RFA 项目的映射

| RFA 需求 | 对应论文 |
|---|---|
| 干预时机预测 | Hadjiantonis '24（数据集）+ Pelikan CHI '16（话轮转换） |
| 干预方式（gaze/言语） | Gillet HRI '26 + Shamekhi ICMI '19 |
| 集体授权的正当性 | Pham DIS '26（所有权=社会信号） |
| 干预的群体效应 | de Rooij HAI '23 + Geerts 2021 |
| 复现起点 | Tanneberg IROS '24（AttentiveSupport） |
| UIST 范式模板 | Jin UIST '26（设计空间 → WoZ 验证） |

---

## 维护

- 新条目请附：年份 / 会议 / 等级 / DOI 或 arXiv 链接 / 一句话要点 / 🎯 标注。
- "待核对"标记表示 DOI 需在引用前人工确认。
- BibTeX 汇总见 `refs.bib`。

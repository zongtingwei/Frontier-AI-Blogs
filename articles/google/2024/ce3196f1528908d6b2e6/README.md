# 报告：基于真实案例的生成式 AI 滥用战术分类

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/4d7d8f4a26c1752e7604df176ebe339a4395f68bc00454cecbf2f3ead130b80b.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2024-06-05

报告由 Google DeepMind、Jigsaw 与 Google.org 的研究人员撰写，基于 2023 年 1 月至 2024 年 3 月间约 200 起媒体报道的滥用事件（去重后 191 起）的定性分析，结合既有文献，构建生成式 AI（GenAI）滥用战术分类。分类区分两大类：利用 GenAI 能力的 10 种战术（如 Impersonation、Sockpuppeting、Appropriated Likeness、NCII、CSAM、Falsification、Counterfeit、IP Infringement、Scaling & Amplification、Targeting/Personalisation），以及攻击 GenAI 系统本身的 8 种战术（如 Prompt Injection、Jailbreaking、Poisoning、Model Extraction 等）。主要发现：约九成案例属于利用系统能力而非直接攻击系统；最常见战术是操纵人物形象与伪造证据；首要目标是操纵舆论（27%），其后为牟利（21%）与诈骗（18%）；大多数滥用并不需要高技术门槛，只需利用易获取的生成能力。报告还归纳了按目标组织的滥用策略（如虚假信息、内容农场、名人诈骗广告、数字复活等），并提出预 inoculation（prebunking）等非技术干预建议。

### 用途

可用于信任与安全团队、政策制定者和研究者了解现实中 GenAI 滥用的具体战术、动机与组合策略，指导安全评测、对抗测试和针对性缓解设计；附录提供目标与策略的完整清单，便于直接引用分类框架。

### 证据与限制

数据完全来自媒体报道，存在报道偏差：隐蔽攻击和低可见度伤害可能被低估；分析仅覆盖 2023 年 1 月至 2024 年 3 月，是时间点快照而非纵向结论；动机推断依赖报道上下文，非确定性；绝大多数案例涉及文本提示模型而非真正多模态使用；针对系统的真实攻击仅记录两例，实际数量可能更高。

[原文](https://arxiv.org/pdf/2406.13843)

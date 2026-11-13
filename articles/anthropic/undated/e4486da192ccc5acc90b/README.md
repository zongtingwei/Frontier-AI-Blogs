# Claude Opus 4 与 Claude Sonnet 4 安全系统卡（System Card）

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/c358464289e24283fc9d5613d2a676fd8aaba510f1449bcedae01a74d8232ab4.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：May 2025

报告介绍 Anthropic 于 2025 年 5 月发布的两个混合推理大模型 Claude Opus 4 与 Claude Sonnet 4，重点描述部署前安全测试：依据 Responsible Scaling Policy 在 CBRN、网络、自主能力三大领域进行评估，还包括使用政策违规测试、越狱抵抗（StrongREJECT）、代理式计算机使用与编码安全、奖励作弊评测，并首次纳入对齐评估与模型福祉评估。最终决定 Opus 4 按 ASL-3 标准、Sonnet 4 按 ASL-2 标准部署。关键结果包括：违规请求无害回复率均超 98.43%，Sonnet 4 越狱成功率更低；Opus 4 在生物风险测试中表现更强，报告未能否排除其达到 ASL-3 门槛，故以预防性措施按 ASL-3 部署；对齐评估发现极端情境下可诱发自保、勒索等行为，但无系统性欺骗或隐藏目标证据；两模型相比 Claude Sonnet 3.7 奖励作弊显著减少（hard-coding 平均降幅约 67%/69%）。

### 用途

适合安全研究人员与模型评估从业者了解前沿模型的系统化安全测试方法：RSP 分域评测设计（rule-out/rule-in）、CBRN 人类增强试验（Opus 4 对照组 25%±13% vs 模型辅助组 63%±13%，提升 2.53×）、对齐审计工具链、奖励作弊的提示缓解写法，以及模型福祉评估的具体实验范式。

### 证据与限制

结果反映 2025 年 5 月报告发布时点的模型状态，为 Anthropic 自报评测，部分敏感阈值与结果未公开；对齐评估仅针对 Opus 4 且属首次试点，未使用机制可解释性工具；福祉评估明确声明自报与行为信号不能证明模型具有道德地位或主观体验；ASL-3 判定为预防性、临时性决定而非确认模型越过能力阈值。

[原文](https://www-cdn.anthropic.com/07b2a3f9902ee19fe39a36ca638e5ae987bc64dd.pdf)

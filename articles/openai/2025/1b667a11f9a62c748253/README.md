# OpenAI 评估发布 gpt-oss 开源权重模型的最坏情况前沿风险

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-05

论文提出恶意微调（MFT）方法，将 gpt-oss 分别在生物风险（用带网页浏览的 RL 环境训练威胁制造相关任务）和网络安全（用智能体编程环境训练解 CTF 挑战）两个领域微调至能力最大化，并与开源及闭源模型对比前沿风险评测。结果显示 MFT gpt-oss 弱于 OpenAI o3（后者在生物与网络安全上低于 Preparedness High 能力级别），相比开源模型 gpt-oss 可能边际提升生物能力但未实质推进前沿。

### 用途

了解 MFT 评测框架的具体构建方式（RL 环境、CTF 训练），可作为评估未来开源权重模型潜在危害的参考做法；结论支持了当时发布该模型的决策。

### 证据与限制

结果基于论文所用评测设置与当时模型版本；“可能边际提升生物能力”为作者表述，结论限于生物与网络安全两领域，不覆盖其他风险类型。

[原文](https://openai.com/index/estimating-worst-case-frontier-risks-of-open-weight-llms)

# Google DeepMind 副总裁访谈：Gemini 后训练如何重回前沿

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-22

博客为对 Gemini 后训练负责人 Melvin Johnson 的问答访谈。他介绍团队从零重建编码与智能体数据、后训练方案和评测流水线，并通过 Flash 3.5 至 3.8 的小模型快速迭代反馈到新基座模型。模型行为被当作工程问题管理，例如 Neon 相比 Carbon 将服务不足降低 43%、过度越权降低 13%；Helium 在默认思考档以减少逾 40% 输出 token 达到 Hydrogen 的最高智能分数，内部编码测试估计成本低 20% 至 30%，编辑被撤销频率降低 40%。超过 10 万 Google 工程师采用智能体优先工作流提供日常盲测反馈。

### 用途

了解 Google 当时后训练迭代方法、智能体行为评测指标（服务不足、越权、诚实性）以及分层安全防护（沙箱权限边界、思维链不惩罚不优化的监控规则）的具体做法，可作为构建可靠智能体的实践参考。

### 证据与限制

所有数据（如 43%、40%、0.09% 错位动作率、99.2% 诚实通过率）均为 Google 官方自报或内部评测结果，未经独立验证；效率与成本为估算值。文中关于研究流程的描述属公司自述，RSI 相关内容说明研究人员全程监督，非自主智能体研发。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson)

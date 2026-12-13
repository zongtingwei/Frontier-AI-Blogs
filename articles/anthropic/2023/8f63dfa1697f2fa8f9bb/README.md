# Claude 的宪法：Constitutional AI 的原则与训练方法介绍

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-05-09

博客介绍 Anthropic 的 Constitutional AI（CAI）方法：用一组明确的“宪法”原则替代大规模人类反馈来引导模型价值。训练分两阶段，先让模型依据原则自我批评和修改回答，再用基于原则的 AI 反馈进行强化学习。官方报告称 CAI 训练在无害性和有用性上同时优于 RLHF，模型对对抗性输入反应更恰当且不回避，其无害性训练完全来自 AI 监督而未使用人类无害性数据。宪法原则来源包括《世界人权宣言》、Apple 服务条款、DeepMind 的 Sparrow 原则、非西方视角及 Anthropic 自身研究，博客末尾完整列出全部原则。

### 用途

可了解 CAI 的两阶段训练流程、宪法原则的具体来源与设计经验（如简短原则泛化更好、可加入原则抑制模型说教倾向），以及完整原则清单，适合研究 AI 价值对齐、可扩展监督和模型行为调整方法的读者参考。

### 证据与限制

内容反映博客发布时的方法与 Claude 版本，官方明确表示宪法未定稿且会继续迭代；效果结论来自 Anthropic 自报测试，属厂商报告而非独立评测；宪法不能解决所有问题，模型边界判断仍会产生争议；原则选择反映设计者自身取舍。

[原文](https://www.anthropic.com/news/claudes-constitution)

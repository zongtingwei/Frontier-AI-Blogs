# Claude Opus 5.6 与 Sonnet 5.6 发布：模型能力、基准与安全防护说明

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-21

官方博客介绍 Claude Opus 5.6 与 Sonnet 5.6 两个模型，定价与各自前代相同。Opus 5.6 在视觉、空间感知和复杂编码任务上有明显提升，例如 FrontierCode 2.0 得分 57.6%；Sonnet 5.6 定位日常高流量工作，并成为 claude.ai 免费计划的默认模型。两个模型均部署网络安全、生物学、密码学分类器，把高风险请求重定向到旧模型；LLM 预训练研究的分类器仅 Opus 5.6 拥有，Sonnet 5.6 没有该分类器，仅在训练层面限制预训练相关知识。官方还推迟了 Opus 5.6 发布以加强防护，判定其在无防护时达到生物安全 CB-2 阈值。

### 用途

用于了解两个模型的能力边界、基准对比、定价与安全分类器覆盖范围；开发者可据此选择模型、预期哪些领域请求会被重定向，并查阅系统卡获取完整安全测试细节。

### 证据与限制

性能数据为厂商自报的基准测试和内部评估，RoboDojo Sim 为官方自行运行，CVE Rediscovery 为关闭网络安全和生物防护的内部评估，成本为基于 token 计数的估算；客户评价来自早期测试者且部分为内部基准，不能等同于独立验证或真实生产效果。防护误拦截率以测试期为限，可能随时间变化。

[原文](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)

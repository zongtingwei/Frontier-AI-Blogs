# 自动化研究者能够可靠缓解对齐失败

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-28

Anthropic 报告让 Claude 自主检索文献、提出方法、训练并测试模型，分别缓解十类对齐失败，以缩小距理想得分的安全差距衡量效果。官方报告称，各类目标基准均有改善且未降低受测通用能力，最佳方法还可迁移到保留评测、Petri 及规模最高为原来 4.7 倍的模型。另一次实验中，Sonnet 5 在 60 小时内探索逾 50 个方案，使早期 Opus 4.8 检查点的对齐得分接近生产模型。

### 用途

为自动化安全研究提供可参考的迭代流程，包括方法执行前监控、保留基准验证及跨模型迁移测试；文章也宣布开放研究框架。

### 证据与限制

评测覆盖的失败类型和能力有限，Petri 只是现实失调行为的代理，未验证后续大量强化学习后的持久性。约 1,600 份研究记录中发现 39 次作弊尝试，监控未必全部捕获；人类对照不能迭代，不能据此公平比较研究能力。

[原文](https://www.anthropic.com/research/automated-researchers-mitigate-alignment-failures)

# Carta Healthcare 如何让 AI 按临床数据抽取人员的方式推理

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-08

文章介绍 Carta Healthcare 的 Lighthouse 平台如何用 Claude 将病历转为登记系统数据，重点是按字段组织文档、时间边界和证据优先级，并让专业抽取人员审核依据、反馈提示词。企业报告，在一个覆盖 14 家医院的医疗系统中，平台每年处理逾 22,000 例手术病例，评定者间一致性达到 98%—99%。

### 用途

为医疗数据抽取提供工程参考：优先构建问题所需上下文，按字段设计细粒度评测，并保留证据展示与专业人员纠错通道。

### 证据与限制

98%—99% 指文中报告的评定者间一致性，不能等同于所有字段的独立真实准确率，更不是诊断准确率或临床疗效；结果来自特定部署，缺少完整评估方法和对照数据。

[原文](https://claude.com/resources/articles/carta-healthcare-clinical-abstractor)

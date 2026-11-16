# Gemini 1.0：原生多模态训练、评测结果与分级部署

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-12-06

博客介绍 Gemini 1.0 从预训练起使用多种模态，再以多模态数据微调，并提供面向复杂任务、广泛任务和设备端的 Ultra、Pro、Nano。官方报告 Ultra 在32项常用学术基准中的30项超越当时最佳结果，MMLU 得分90.0%，MMMU 得分59.4%；同时介绍代码生成、安全评估及产品部署，当时 Pro 开始接入 Bard，Ultra 仍在进行安全检查和进一步优化。

### 用途

可用于梳理原生多模态训练与不同部署规模的关系，并以文中评测指标、技术报告入口和安全测试说明作为进一步核查的起点。

### 证据与限制

性能数字来自官方评测；MMLU 使用了让模型更充分推理的评测方法，不能直接等同于普通交互表现。基准成绩不代表全面超越人类，原文也承认事实准确性、依据和归属等问题仍待解决。

[原文](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai)

# GPT-6 Sol 与 GPT-6 Luna 发布博客：更低成本的 GPT-6 系列模型

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-22

博客介绍 GPT-6 Sol 和 GPT-6 Luna 两款新模型，采用与 GPT-6 Astra 类似的训练方法，主打成本效率，API 价格较 GPT-5.6 对应型号降低50%。官方报告称 Sol 在 AutomationBench 得分33.2%，成本仅为 Claude Opus 5 的约9%；在 DeepSWE v1.1 得分68.8%，接近 Claude Fable 5 的69.9%且单任务成本低约80%。同时博客介绍提示缓存改进（缓存读取折扣90%）、事实性错误率约为前代一半，以及 Sol/Luna 在 ChatGPT Work、Codex 和 API 中的可用方式。

### 用途

可用于了解当时 Sol/Luna 的定位、定价与各项评测结果，以及在 API 中优化提示缓存的具体工具和配置选项（如缓存诊断工具、显式断点、调整推理力度不破坏缓存）。

### 证据与限制

所有评测数据为 OpenAI 自报结果，竞争对手部分分数取自公开报告且存在口径差异（如 Claude Fable 5.1 成本未计入约40%任务的 Opus 5 回退成本）；事实性评测基于用户标记错误的非典型对话；对齐评测测试的是刻意设置的困难情境，不代表典型使用失败率；评测环境与生产版 ChatGPT 可能存在差异。

[原文](https://openai.com/index/introducing-gpt-6-sol-and-luna)

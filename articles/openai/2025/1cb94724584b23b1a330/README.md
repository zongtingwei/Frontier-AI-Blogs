# 在 API 中推出 GPT‑4.1

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-04-14

文章介绍当时通过 API 发布的 GPT‑4.1、mini 和 nano，均支持最多百万 token 上下文，重点改进编码、指令遵循与长上下文理解。官方报告 GPT‑4.1 在 SWE-bench Verified 达到54.6%，并介绍面向多轮指代检索的 OpenAI-MRCR 和多跳推理的 Graphwalks。文章还列出不同型号的成本与延迟定位，以及合作企业的内部测试案例。

### 用途

适合了解这一代模型的能力取舍，并参考其评测设计，为代码修改、文档检索与多跳推理分别设置验证任务。

### 证据与限制

SWE-bench 分数排除了500题中的23题，若计为失败则为52.1%；结果依赖提示和工具配置。企业案例属于内部自报，百万上下文容量不保证复杂推理准确，价格与可用性均为当时信息。

[原文](https://openai.com/index/gpt-4-1)

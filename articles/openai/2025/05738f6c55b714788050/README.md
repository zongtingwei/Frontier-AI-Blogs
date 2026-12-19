# OpenAI 发布 GPT-5：统一系统介绍博客

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-07

官方博客介绍 GPT-5 为统一系统，包含快速响应模型、GPT-5 thinking 深度推理模型和实时路由器，根据问题复杂度和用户意图自动选择模型。博客报告该模型在数学（AIME 2025 无工具 94.6%）、编码（SWE-bench Verified 74.9%）、多模态（MMMU 84.2%）和健康（HealthBench Hard 46.2%）等基准创当时新高；与 GPT-4o 相比事实错误减少约 45%，欺骗率从 o3 的 4.8% 降至 2.1%，谄媚回复从 14.5% 降至 6% 以下。博客还介绍新的 safe completions 安全训练方式、面向生物风险的防护措施，以及免费、Plus、Pro、Team 等各档用户的可用性安排。

### 用途

可用于了解 GPT-5 当时的系统架构（路由器、thinking 模式、GPT-5 pro）、各基准具体分数与访问分层方式；开发者可据此了解在 Codex CLI 中的编码能力定位，以及提示语“think hard about this”触发推理的用法。

### 证据与限制

所有评测数据为 OpenAI 自报结果，其中 SWE-bench 使用自行固定的 n=477 任务子集，AIME 有无工具的结果不可直接对比；健康领域分数为基准测评而非临床验证，博客明确说明 ChatGPT 不能替代医疗专业人员；生物风险防护基于 precautionary approach，博客称无确凿证据表明模型可帮助新手造成严重生物危害。

[原文](https://openai.com/index/introducing-gpt-5)

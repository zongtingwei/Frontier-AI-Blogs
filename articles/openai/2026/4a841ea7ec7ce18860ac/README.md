# GPT‑5.3‑Codex‑Spark 研究预览：面向实时编码的低延迟小模型

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-02-12

OpenAI 发布 GPT‑5.3‑Codex‑Spark 研究预览，是首个为实时编码设计的模型，基于与 Cerebras 的合作，在 Cerebras Wafer Scale Engine 3 上运行，输出速度超过 1000 tokens/秒。模型面向 Codex 中的即时交互，做针对性编辑与逻辑调整，保持轻量工作风格，不自动运行测试。发布时为纯文本、128k 上下文窗口，向 ChatGPT Pro 用户提供，API 仅开放给少数设计伙伴；同时官方报告对全部模型降低了端到端延迟（每轮次开销降 80%、每 token 开销降 30%、首 token 时间降 50%）。

### 用途

开发者可在 Codex 应用、CLI 和 VS Code 扩展中试用实时编码协作模式，并了解该博客介绍的低延迟服务架构与延迟优化手段；评测数字可作为模型选型参考。

### 证据与限制

仅限 ChatGPT Pro 用户的研究预览，API 只开放给少量设计伙伴；使用受独立限流约束，高峰期可能出现排队或访问受限。SWE-Bench Pro 与 Terminal-Bench 2.0 成绩为官方自报评测结果，用时为估算值；模型输出纯文本、上下文为 128k，安全评估结论是未达 Preparedness Framework 高能力阈值。

[原文](https://openai.com/index/introducing-gpt-5-3-codex-spark)

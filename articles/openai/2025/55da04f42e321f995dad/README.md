# GPT‑5.1‑Codex‑Max 发布：支持 compaction 的长时程编码模型

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-19

博客介绍 GPT‑5.1‑Codex‑Max，一款为长时程、复杂编码任务设计的智能体编码模型，首次原生训练通过 compaction 跨多个上下文窗口工作，可在单任务中处理数百万 token，用于项目级重构、深度调试和多小时智能体循环。在 SWE-bench Verified 上 xhigh 档达 77.9%（对比 GPT‑5.1‑Codex high 的 73.7%），medium 档在少用 30% 思考 token 的情况下优于 GPT‑5.1‑Codex 同档表现。该模型可在 Codex 的 CLI、IDE 扩展、云端和代码评审中使用，并替代 GPT‑5.1‑Codex 成为默认模型。

### 用途

可用于评估是否将 Codex 工作流升级到该模型：长时重构、多小时智能体任务可借 compaction 避免上下文溢出；medium 档适合日常任务以降低 token 开销，xhigh 档适合对时延不敏感的难题；博客给出三项基准（SWE-bench Verified、SWE-Lancer IC SWE、Terminal-Bench 2.0）数据可作选型参考。

### 证据与限制

模型仅建议用于 Codex 或类 Codex 环境中的智能体编码任务，不用于通用场景；基准均在开启 compaction、Extra High 推理档下运行，Terminal-Bench 2.0 使用 Codex CLI 与 Laude Institute Harbor harness；API 访问当时尚未开放，仅限 ChatGPT Plus、Pro、Business、Edu、Enterprise 计划；内部 95% 工程师周使用率与 PR 增长 70% 为 OpenAI 自报数据；官方称其网络安全能力未达 Preparedness Framework 的 High 级。

[原文](https://openai.com/index/gpt-5-1-codex-max)

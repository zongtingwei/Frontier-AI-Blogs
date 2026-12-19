# GPT-6 Sol 与 Luna 发布：更低价格的中端模型与缓存改进

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-22

博客介绍 GPT-6 Sol 和 Luna 两款新模型，采用与 GPT-6 Astra 类似的训练方法，API 价格较 GPT-5.6 促销价降低 50%（Sol 输入 $2/输出 $10，Luna 输入 $0.10/输出 $0.50，每百万 token）。官方评测显示：AutomationBench 上 GPT-6 Sol（xhigh）得 33.2%，超过 Claude Opus 5（max）的 26.9% 且成本仅其 9%；DeepSWE v1.1 上 Sol 得 68.8%，Luna 得 66.6%；OSWorld 2.0 offline 上 Sol（xhigh）得 60.5%。内部事实性评测中 Sol 错误率约为前代一半，Luna 在更高 effort 下以约百分之一的成本匹配 GPT-5.6 Sol。同时改进了 prompt caching，缓存输入读取享 90% 折扣，并提供监控面板、缓存保留的 effort/工具调节和显式断点等优化手段。模型自发布日起向 Plus、Pro、Business、Enterprise、Edu 用户在 ChatGPT Work 和 Codex 开放，Free 和 Go 用户可在桌面应用使用 Luna，API 名为 gpt-6-sol 和 gpt-6-luna。

### 用途

帮助开发者按成本-智能曲线选型：日常与大规模任务可选低成本的 Sol/Luna，复杂项目仍用 Astra；缓存优化指南和诊断工具可用于降低长对话与 agent 应用的实际开销。

### 证据与限制

评测数据来自 OpenAI 自报的研究环境或 API 结果，竞争对手分数取自公开报告且 Claude Fable 5.1 部分成本未计入 Opus 5 fallback 费用；事实性评测基于用户标记错误的非典型对话，不代表日常错误率；对齐评测针对困难场景设计，不反映典型使用失败率；评测输出与生产版 ChatGPT 可能因系统提示和工具差异而不同。

[原文](https://openai.com/index/introducing-gpt-6-sol-and-luna)

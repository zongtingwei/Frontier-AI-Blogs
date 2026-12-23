# Google DeepMind 为 AI agent 引入实时安全监督机制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-22

Google DeepMind 介绍其内置安全监督 agent，一种在 agent 动作执行前进行拦截检查的主动防御机制，结合规则代码、Open Source Insights 等 Google 工具与选择性 AI 推理。在 Gray Swan AI 对 Gemini 3.8 Flash 的测试中，该机制在现有防护基础上将成功的提示注入攻击削减近 3 倍；在 Google 内部实际工作流中，近 99% 的动作可无中断通过。

### 用途

了解 agent 动作级安全防护的一种具体架构（规则过滤加选择性 AI 审查），以及提示注入防护和误拦截率的量化测试结果，可用于设计 agent 安全监督层。

### 证据与限制

提示注入削减倍数来自 Gray Swan AI 在 Gemini 3.8 Flash 上的测试；99% 通过率基于 Google 内部工作流，属厂商自报数据，博客为早期评估摘要，未给出方法细节。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/security-oversight-ai-agents)

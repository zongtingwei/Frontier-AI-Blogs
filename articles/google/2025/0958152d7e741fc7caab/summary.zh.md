---
article_id: 0958152d7e741fc7caab
source_content_hash: e00ebd35d60ff5a245d789f6c3c59e510bcb6017bff7497c9ee432a169956b0a
generated_at: '2026-11-16T12:48:32+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: e00ebd35d60ff5a245d7
source_anchor: using 20-30% less tokens in our evaluations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:31+00:00'
  source_content_hash: e00ebd35d60ff5a245d789f6c3c59e510bcb6017bff7497c9ee432a169956b0a
  reading_scope: full_text
---

# Gemini 2.5 系列更新：Deep Think、原生音频输出与开发者工具

博客（I/O 2025 期间）介绍 Gemini 2.5 更新：官方报告更新版 2.5 Pro 以 ELO 1415 领先 WebDev Arena 并登顶 LMArena，集成 LearnLM 后在五项学习科学原则评测中均优于顶级模型；实验性增强推理模式 Deep Think 在 2025 USAMO、LiveCodeBench 和 MMMU（84.0%）表现突出；2.5 Flash 在关键基准提升且评估中少用 20-30% token。新能力包括 Live API 的原生音频输出与情感对话、Project Mariner 计算机使用能力接入 API、间接提示注入防护增强、思维摘要、思考预算扩展至 2.5 Pro 及 MCP 支持。

**阅读价值：**开发者可了解新的 API 功能（原生音频、TTS 多说话人、思考预算、MCP）、安全改进及各模型可用时间表，用于规划应用集成。

**证据与限制：**基准成绩与 token 节省均为官方自报；Deep Think 当时处于安全评估阶段，仅向受信任测试者开放；2.5 Flash 的全面可用计划在 6 月初，属当时安排。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-updates-io-2025)

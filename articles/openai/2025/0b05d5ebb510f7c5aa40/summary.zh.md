---
article_id: 0b05d5ebb510f7c5aa40
source_content_hash: 7f4c2ff33408a754933508ac7a7c252094a38753d8223c2bda883e0f5fccac07
generated_at: '2026-12-19T06:32:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7f4c2ff33408a7549335
source_anchor: Built on GPT‑5 and the Responses API, the system now runs a coordinated
  workflow
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:14+00:00'
  source_content_hash: 7f4c2ff33408a754933508ac7a7c252094a38753d8223c2bda883e0f5fccac07
  reading_scope: full_text
---

# Consensus 基于 GPT-5 与 Responses API 构建多智能体科研助手 Scholar Agent

博客介绍 Consensus 用 GPT-5 和 Responses API 搭建 Scholar Agent 多智能体系统，覆盖超 2.2 亿篇论文的检索与综合。系统由规划、搜索、阅读、分析四个分工明确的智能体协作，每个答案附带可溯源的 research context pack；内部评测显示 GPT-5 在工具调用准确性和规划稳定性上优于 GPT-4.1、Sonnet 4 和 Gemini 2.5 Pro。产品采用面向研究者的直销策略，用户超 800 万，收入一年增长 8 倍，并上线面向临床医生的 Medical Mode。

**阅读价值：**了解多智能体架构如何通过窄职责分工降低幻觉、以及 context engineering（先生成证据包再生成答案）在科研检索产品中的具体实现；Responses API 相比 Chat Completions 在子智能体调用控制、可靠性与成本上的差异也有参考价值。

**证据与限制：**内容由 OpenAI 与企业方自述，评测对比缺乏第三方验证，具体指标数值未公开；效率提升（周级任务缩短至分钟）为官方报告，非独立验证；产品的长期可用性与后续演进以官方最新信息为准。

[原文](https://openai.com/index/consensus)

---
article_id: 2d3f89dcb26c21ad6807
source_content_hash: bb7fd2172e06454b2691fd4d50ec99b1fa0586172c4b1e40d24d6cc45440e51b
generated_at: '2026-11-16T12:48:29+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: bb7fd2172e06454b2691
source_anchor: 2.5 Pro scores 63.8% with a custom agent setup
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:29+00:00'
  source_content_hash: bb7fd2172e06454b2691fd4d50ec99b1fa0586172c4b1e40d24d6cc45440e51b
  reading_scope: full_text
---

# Gemini 2.5 Pro 实验版发布：思维模型与基准成绩

博客介绍 Gemini 2.5 系列，首个发布为实验版 2.5 Pro，称其为思维模型，可在回答前推理。官方报告其以显著优势登顶 LMArena，无需多数投票等增加成本的技术即领先 GPQA 和 AIME 2025 等数学科学基准，在无工具使用条件下于 Humanity's Last Exam 得 18.8%；编程方面在 SWE-Bench Verified（自定义智能体设置）达 63.8%。模型支持 100 万 token 上下文窗口（200 万即将推出）。

**阅读价值：**开发者与企业可了解 2.5 Pro 的推理与编程能力、获取渠道（Google AI Studio、Gemini 应用、后续 Vertex AI）及模型架构方向，用于评估复杂任务适用性。

**证据与限制：**所有成绩均为 Google 官方自报基准结果，当时为实验版且定价未公布；博客未提供独立复现验证。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025)

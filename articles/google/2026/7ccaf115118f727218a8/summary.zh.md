---
article_id: 7ccaf115118f727218a8
source_content_hash: f313f32143305ffe1dfc6b446e43bed39bb244bc6bc3a261264c7b0010a15fa4
generated_at: '2026-11-16T11:07:01+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f313f32143305ffe1dfc
source_anchor: enabling robots to read complex gauges and sight glasses
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:00+00:00'
  source_content_hash: f313f32143305ffe1dfc6b446e43bed39bb244bc6bc3a261264c7b0010a15fa4
  reading_scope: full_text
---

# Gemini Robotics-ER 1.6：增强具身推理的机器人模型

Google发布Gemini Robotics-ER 1.6，专注视觉空间理解、任务规划与成功检测等机器人推理能力，可通过原生调用Google Search、VLA模型等工具执行任务。相比Gemini Robotics-ER 1.5和Gemini 3.0 Flash，其在指点、计数、成功检测上有提升，并新增仪表读数能力——该能力源于与Boston Dynamics的合作，通过agentic vision（视觉推理结合代码执行）读取压力表、液位计等。模型已通过Gemini API和Google AI Studio向开发者开放。

**阅读价值：**开发者可了解该模型的指点、多视角成功检测和仪表读数等具体能力及使用方式，官方还提供入门Colab示例。

**证据与限制：**基准对比数据为博客自报，多视角成功检测的两组评测样例不同、不可直接比较；模型为预览版，实际机器人部署效果未见验证。

[原文](https://deepmind.google/blog/gemini-robotics-er-1-6)

---
article_id: 8f6af8c44a4a1bfb5de3
source_content_hash: 548a63fd0617d23ee1b22a335a57e293c60e2da6485c6b75a6aded1728c7a119
generated_at: '2026-11-18T04:23:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 548a63fd0617d23ee1b2
source_anchor: Both models deliver better results on demanding tasks with fewer output
  tokens
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T04:23:29+00:00'
  source_content_hash: 548a63fd0617d23ee1b22a335a57e293c60e2da6485c6b75a6aded1728c7a119
  reading_scope: full_text
---

# GPT-6.2 Astra 与 GPT-6.2 Sol 发布：定位、基准成绩与定价

博客介绍 OpenAI 发布两款模型：GPT-6.2 Astra 面向复杂专业工作，GPT-6.2 Sol 面向日常任务。官方报告称 Astra 在 Agents' Last Exam 比 GPT-6 Astra 高 5.2 分且成本低于三分之一，在 Terminal-Bench-Science 0.1 高出 9 个百分点；Sol 在 Cognition FrontierCode 2.0 上以约五分之一成本接近 Astra。两模型网络安全能力达 Preparedness Framework 的 Critical 阈值，Astra 首次对外发布即达 AI 自我改进 High 阈值，官方为此加强了监控与干预措施。

**阅读价值：**帮助开发者和企业了解两款模型的适用场景、API 定价（Astra 每百万 tokens 输入 8 美元/输出 40 美元、缓存输入 0.40 美元，Sol 沿用 2/0.10/10 美元）以及缓存复用、Ultrafast 订阅权限等使用细节。

**证据与限制：**各项基准分数、成本对比与安全阈值均为 OpenAI 自报，部分对比结果（如 Fable 5.2）依赖第三方报告或排除特定任务的口径；安全性评估基于其内部 Preparedness Framework，缺乏独立验证。

[原文](https://openai.com/index/introducing-gpt-6-2-astra-sol)

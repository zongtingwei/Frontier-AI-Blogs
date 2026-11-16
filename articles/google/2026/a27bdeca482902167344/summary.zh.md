---
article_id: a27bdeca482902167344
source_content_hash: 2f928a66e46bcc9fb9a57755952c50d0a6c0e5011f51d76021c60bc2c1be9173
generated_at: '2026-11-16T13:05:01+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 2f928a66e46bcc9fb9a5
source_anchor: It allows robots to chat with humans, understand the physical world,
  and plan multi-step tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:05:01+00:00'
  source_content_hash: 2f928a66e46bcc9fb9a57755952c50d0a6c0e5011f51d76021c60bc2c1be9173
  reading_scope: full_text
---

# Gemini Robotics ER 2提升机器人时序推理与协作

博客介绍 Gemini Robotics ER 2，将其定位为机器人的高层具身推理模型，可与人对话、理解物理环境、规划多步任务，并把执行交给底层 VLA 模型或导航接口。它支持连续视频进度分类、关键时刻定位、工具调用和多机器人协作；官方报告称其在进度分类任务中准确率为57.4%，在关键时刻定位中准确率为91.3%、平均绝对距离为0.96秒，并在多种工具编排和安全基准上优于 ER 1.6。

**阅读价值：**可用于研究视频驱动的任务进度跟踪、机器人工具编排、低延迟实时控制、多机器人协作及安全约束执行。

**证据与限制：**所列数字来自博客描述的官方评测，未在文中完整说明数据集、样本量、基线配置或统计不确定性；性能与安全结论不等同于真实部署中的可靠性或临床、工业结果。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-robotics-er-2)

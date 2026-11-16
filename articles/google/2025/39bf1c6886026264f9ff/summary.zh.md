---
article_id: 39bf1c6886026264f9ff
source_content_hash: 3b2eee7cf05a45f6a1fc95d1ed098f700fbc51f675d5f74bfeb87c70ef829e21
generated_at: '2026-11-16T12:48:12+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 3b2eee7cf05a45f6a1fc
source_anchor: Today, we’re introducing Jules Tools, our new lightweight, command-line
  interface
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:11+00:00'
  source_content_hash: 3b2eee7cf05a45f6a1fc95d1ed098f700fbc51f675d5f74bfeb87c70ef829e21
  reading_scope: full_text
---

# Google 推出 Jules Tools 命令行界面与 Jules API 早期预览

博客介绍 Google AI 编码代理 Jules 的两项新发布：Jules Tools——可在终端中启动、停止和验证任务的轻量命令行界面；以及 Jules API 早期预览，可将 Jules 接入自有系统，如在 Slack 报 bug 时触发任务、接入 CI/CD 流水线。博客还提到近期改进：降低延迟、修复环境配置和文件系统问题，并已上线文件选择器、记忆偏好和环境变量管理功能。

**阅读价值：**开发者可了解如何通过命令行将 Jules 纳入日常工作流，以及 API 触发方式（Slack、CI/CD）用于自动化修复和测试任务；具体更新清单可查阅 Jules changelog。

**证据与限制：**API 为早期预览，功能范围以 changelog 为准；博客未提供延迟降低或修复问题的具体数据。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-labs/jules-tools-jules-api)

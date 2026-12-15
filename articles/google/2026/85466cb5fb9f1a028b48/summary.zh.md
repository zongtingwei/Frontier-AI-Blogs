---
article_id: 85466cb5fb9f1a028b48
source_content_hash: f31a6635085fbd31862ab269522b6531d8777553f76241c2f27587d8ec2b4ae3
generated_at: '2026-12-15T03:52:28+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f31a6635085fbd31862a
source_anchor: Gemini Live works while you talk, handling multiple requests in parallel
  and chiming in with timely updates.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:52:28+00:00'
  source_content_hash: f31a6635085fbd31862ab269522b6531d8777553f76241c2f27587d8ec2b4ae3
  reading_scope: full_text
---

# Gemini Live 扩展为可并行执行任务的语音 agent

官方博客当时介绍，Gemini Live 从问答助手扩展为可执行任务的 agent：可边对话边并行处理请求、在任务完成或有更新时插话，并结合摄像头或屏幕共享，将物品整理到 Sheets 或把比较结果写入 Docs。用户可挂断、锁屏或切换应用，任务继续跨已连接的 Google 应用和网页执行并发送通知；开启 Memory 后，恢复对话时可接续进度并主动提及已完成任务和未结事项。

**阅读价值：**适合在通勤、做饭等免手持场景交办多步事务，并通过顶部活动管理器实时查看步骤、打开生成的 Docs、Sheets 或链接。

**证据与限制：**官方称过去6个月每日使用人数翻倍、语音响应提速超过30%，均为企业自报数据。发送邮件、编辑共享文档或更新日历邀请前，Gemini 按设计会先请求许可；History 开启时才可查看记录，用户可管理连接应用和隐私设置。当时这些能力在 Android 和 iOS 上逐步免费推出，支持70多种语言和方言。

[原文](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-live-agent)

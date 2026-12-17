---
article_id: 54821588c30fdc9d0d64
source_content_hash: f998a31c0fa12e97ff4a8e4bcb129de2b8dedb80635346331df1e5a2aea78d1c
generated_at: '2026-12-17T05:36:45+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f998a31c0fa12e97ff4a
source_anchor: With message streaming, you can follow an agent's progress in
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:44+00:00'
  source_content_hash: f998a31c0fa12e97ff4a8e4bcb129de2b8dedb80635346331df1e5a2aea78d1c
  reading_scope: full_text
---

# Google Chat AI 代理支持消息流与会话

博客介绍，开发者当时可通过 Google Chat API 在网页、Android 和 iOS 构建实时流式、多轮代理体验。开启 Agentic features 后，应用会带 Agent 标签并移入 Agents 区域，一对一消息按会话整理；API 可创建会话、列出线程及更新标题和图标，流式功能则支持实时状态、中间步骤、增量文本和用户停止后保留或丢弃部分回复。该更新当时已向 Rapid Release 和 Scheduled Release 域开放，覆盖 Workspace、Workspace Individual 及个人 Google 账号用户。

**阅读价值：**开发者可用会话 API 管理多主题任务线程，并用流式响应展示长任务进度、减少等待，同时提供取消控制。

**证据与限制：**没有管理员或终端用户开关，功能只出现在开发者已启用的 Chat 应用中；旧版 Android 或 iOS 客户端需更新才能查看实时流式回复。

[原文](https://workspaceupdates.googleblog.com/2026/12/ai-agents-in-google-chat-now-support-message-streaming-and-sessions-for-an-improved-experience.html)

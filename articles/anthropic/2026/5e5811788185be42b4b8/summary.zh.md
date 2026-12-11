---
article_id: 5e5811788185be42b4b8
source_content_hash: faf8e503e67411bfb9e140919a4dc63d288aaeddb0328c70955418299c9504c5
generated_at: '2026-12-11T03:01:02+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: faf8e503e67411bfb9e1
source_anchor: 'In auto mode, the server checks each tool call: it allows calls it
  judges safe'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:02+00:00'
  source_content_hash: faf8e503e67411bfb9e140919a4dc63d288aaeddb0328c70955418299c9504c5
  reading_scope: full_text
---

# Claude Managed Agents 自定义工具支持 auto 权限模式

博客当时介绍，自定义工具可将 permission_policy 设为 {"type": "auto"}，由服务器逐次检查调用：安全则允许，高风险则拒绝，无法判断时要求用户确认。应用仍负责执行工具，须先检查 agent.custom_tool_use 事件的 evaluated_permission，并分别按 allow、ask、deny 执行、请求批准或跳过。最新版 SDK 的工具运行器和环境工作器会代为检查。

**阅读价值：**帮助开发者为自定义工具加入按调用风险分流的权限控制，同时保留应用侧执行与审批逻辑。

**证据与限制：**该模式当时在 Claude API、AWS 上的 Claude Platform 及 Google Cloud 上由 Anthropic 管理的 Claude Models 中处于 beta；旧版 SDK 可能执行被拒绝的调用，需先升级，自定义工具默认仍为 always_allow。

[原文](https://claude.com/changelog/auto-mode-for-custom-tools)

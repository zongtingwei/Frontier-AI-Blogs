---
article_id: 3e5d71b347258e084efa
source_content_hash: 48856af6b824988648dd7167885c5b3828ca652ddfca3d0632f3f235a3c8a73a
generated_at: '2026-11-16T12:47:06+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 48856af6b824988648dd
source_anchor: We’re enabling support for multiple Microsoft Exchange endpoints so
  Google Calendar users can view calendar availability
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:47:06+00:00'
  source_content_hash: 48856af6b824988648dd7167885c5b3828ca652ddfca3d0632f3f235a3c8a73a
  reading_scope: full_text
---

# Google Calendar 支持多个 Exchange 端点

Google Calendar 的 Calendar Interop 新增多个 Microsoft Exchange 端点支持，用户可查看多个 Exchange 环境中的日历空闲状态。组织可以为子公司或受信任的外部合作伙伴添加额外 Exchange 服务器端点，每个端点必须使用唯一域名；新增端点后，终端用户通常可在数小时内看到可用性。

**阅读价值：**适合拥有多个 Exchange 环境、子公司或外部合作伙伴的组织，集中查看跨环境的日程空闲状态。

**证据与限制：**该功能要求管理员在 Admin console 的 Calendar Interop management 中配置端点，每个端点必须有唯一域名；原文未说明跨环境事件同步的延迟上限或更复杂拓扑的限制。

[原文](https://workspaceupdates.googleblog.com/2020/11/support-for-multiple-exchange-endpoints.html)

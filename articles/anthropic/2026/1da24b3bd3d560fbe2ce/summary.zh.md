---
article_id: 1da24b3bd3d560fbe2ce
source_content_hash: 6ec27718696bf0ccd9346bd06c6f703d3f2bba0d5ceef4340000d90c7320d224
generated_at: '2026-12-04T12:16:57+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 6ec27718696bf0ccd934
source_anchor: The Compliance API returns transcripts of those sessions, in beta for
  Enterprise organizations.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:57+00:00'
  source_content_hash: 6ec27718696bf0ccd9346bd06c6f703d3f2bba0d5ceef4340000d90c7320d224
  reading_scope: full_text
---

# Compliance API 支持获取本机会话记录

博客介绍，Enterprise 组织可通过测试版 Compliance API，将用户机器上的 Cowork 和 Claude Code 会话纳入审计，但存在部分例外。使用现有 Compliance Access Key，可列出全组织会话、获取单个会话元数据或拉取其 transcript。另有一项独立变化：Claude API 响应携带 `anthropic-workspace-id` 标头，标明请求解析到的 workspace。

**阅读价值：**可将本机工作会话接入合规审计流程，并通过响应标头核对 API 请求所属的 workspace，辅助会话检索与请求追踪。

**证据与限制：**功能当时仅面向 Enterprise 且处于 beta；原文未列举例外，也未说明记录完整性、延迟或保留规则，不能据此保证覆盖全部本机会话。

[原文](https://claude.com/changelog/compliance-api-local-sessions-beta)

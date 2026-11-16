---
article_id: 8a1f4f32a5300a342e5a
source_content_hash: f09e57b6a3bba65c0cbfcd5aced4f97b1722bec4eee9d859830a0286659ddd6a
generated_at: '2026-11-16T11:44:44+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f09e57b6a3bba65c0cbf
source_anchor: users will now see a checkmark icon for senders that have adopted BIMI
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:44+00:00'
  source_content_hash: f09e57b6a3bba65c0cbfcd5aced4f97b1722bec4eee9d859830a0286659ddd6a
  reading_scope: full_text
---

# 通过 BIMI 扩展 Gmail 安全识别

在 2021 年引入 BIMI 后，Gmail 进一步为采用 BIMI 的发件人显示勾选图标。BIMI 要求发件人使用强身份验证并验证品牌标志，勾选图标旨在帮助用户区分合法发件人与冒充者。要为发往 Gmail 等平台的邮件使用 BIMI，组织需要采用 DMARC，并通过认证机构签发的 VMC 验证标志。

**阅读价值：**可用于部署邮件身份认证和品牌标志验证，帮助收件人识别经过认证的发件来源。

**证据与限制：**博客描述的是识别辅助机制，没有声称能够消除垃圾邮件或冒充风险；启用 BIMI 需要满足 DMARC、VMC 等前置条件。

[原文](https://workspaceupdates.googleblog.com/2023/05/expanding-gmail-security-BIMI.html)

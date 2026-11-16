---
article_id: 1c3bd3f96ac109e17a69
source_content_hash: 952ac6db550b3a4ba8f77db3fffd18f119fe2bf9675ed56b2a3897179e45b560
generated_at: '2026-11-16T12:53:24+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 952ac6db550b3a4ba8f7
source_anchor: set retention policies for Google Sites, perform searches of Google
  Sites data, and export Google Sites content
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:23+00:00'
  source_content_hash: 952ac6db550b3a4ba8f77db3fffd18f119fe2bf9675ed56b2a3897179e45b560
  reading_scope: full_text
---

# Google Vault 新增对 Google Sites 的支持

博客介绍 Google Vault 当时开始支持新版 Google Sites，可用于为 Sites 设置保留政策、搜索 Sites 数据并导出 Sites 内容。若已用 Vault 对 Google Drive 文件设置保留，sites 文件将被这些保留覆盖；也可单独设置 Sites 专用保留规则。若 Drive 保留规则设为到期清除，sites 将按这些规则清除。

**阅读价值：**管理员可据此满足对 Google Sites 数据的监管或法律义务，了解受影响版本范围与配置入口。

**证据与限制：**不适用于 Essentials、Business Starter、Business Standard 及 G Suite Basic 客户；无终端用户设置。

[原文](https://workspaceupdates.googleblog.com/2021/04/google-vault-now-supports-google-sites.html)

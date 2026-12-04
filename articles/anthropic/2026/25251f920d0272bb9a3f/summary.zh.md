---
article_id: 25251f920d0272bb9a3f
source_content_hash: 1003362e49ffe35baff3e3e60b6844f4d6e43480fdfbd2d6200914fb570dc651
generated_at: '2026-12-04T12:17:34+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 1003362e49ffe35baff3
source_anchor: You can now give an API key or an
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:34+00:00'
  source_content_hash: 1003362e49ffe35baff3e3e60b6844f4d6e43480fdfbd2d6200914fb570dc651
  reading_scope: full_text
---

# API 密钥可设置到期日期

博客介绍，当时 API 密钥和 Admin API 密钥可设置结束日期，以降低泄露后的损害。在 Claude Console 创建 API 密钥时可选3小时、1天、7天、30天、自定义时长或永不过期；组织若设最长有效期，选项会受上限约束且不能选择永不过期。到期临近时 Anthropic 会邮件通知创建者，但寿命短于7天的密钥无预警；已有密钥不变，可通过 Admin API 的 expires_at 查询。

**阅读价值：**便于按任务期限缩短密钥暴露窗口，并结合组织策略、通知和 API 查询管理密钥生命周期。

**证据与限制：**到期设置不能阻止泄露本身；既有密钥不会自动变更，短于7天的密钥没有到期预警邮件，组织策略还可能限制可选时长。

[原文](https://claude.com/changelog/api-key-expiration)

---
article_id: 65a6288a1c23fec1b956
source_content_hash: 363906311a1469a2dc637ff1fb29d988f992f02b8a2d4db8d85d50f51c8a52f7
generated_at: '2026-11-16T12:53:28+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 363906311a1469a2dc63
source_anchor: Owing to this increased investment in security on iOS devices, we’re
  ending support for the in-app passcode feature
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:28+00:00'
  source_content_hash: 363906311a1469a2dc637ff1fb29d988f992f02b8a2d4db8d85d50f51c8a52f7
  reading_scope: full_text
---

# Google Drive 等 iOS 应用停用应用内密码功能

博客说明 Google 将停止 G Suite 账号在 iOS 版 Google Drive、Docs、Sheets 和 Slides 中使用应用内密码。支持于 2017 年 12 月 4 日结束，功能最早于 2018 年 1 月 8 日从新版本完全移除；用户会收到关闭提示。官方当时建议通过 Google Mobile Management 的 MDM 为整台 iOS 设备实施密码策略，并支持远程擦除企业数据。

**阅读价值：**管理员可将安全控制从单个应用密码迁移到设备级 MDM，统一保护邮件、照片、联系人及 Drive 等企业数据，并管理密码强度、类型、有效期和远程擦除。

**证据与限制：**这些日期和功能状态属于当时的 G Suite 产品安排；博客只描述官方建议和能力，不提供实际部署效果或安全风险评估。

[原文](https://workspaceupdates.googleblog.com/2017/10/turning-down-in-app-passcode-feature-in.html)

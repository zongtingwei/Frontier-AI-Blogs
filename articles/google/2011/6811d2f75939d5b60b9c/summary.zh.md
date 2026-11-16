---
article_id: 6811d2f75939d5b60b9c
source_content_hash: f817343e80f37e70e0582e8465089085650dea1edb68887ee005fb37ddfb6d7e
generated_at: '2026-11-16T12:58:56+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f817343e80f37e70e058
source_anchor: 'Performance improvements: overall sync is between 7x - 14x faster'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:58:56+00:00'
  source_content_hash: f817343e80f37e70e0582e8465089085650dea1edb68887ee005fb37ddfb6d7e
  reading_scope: full_text
---

# Google Apps Directory Sync 发布性能与同步能力更新

新版 Google Apps Directory Sync 提供多项改进，官方报告整体同步速度提高约 7 至 14 倍，并新增 User Profiles 的 Suppressed Domain、givenName 和 familyName 的多 LDAP 属性支持。版本还为 Profile 和 Contact sync 的 serverbusy 错误增加请求限流，为 UserSync 增加挂起上限，并允许在 config-manager 界面清空缓存。

**阅读价值：**目录同步管理员可用这些选项提升同步效率，处理 LDAP 属性映射、服务器繁忙重试、用户挂起限制和缓存维护。

**证据与限制：**7 至 14 倍是博客自报的整体同步改进范围，未说明测试环境、数据规模或基线；博客也未提供各功能的兼容性细节。

[原文](https://workspaceupdates.googleblog.com/2011/06/updated-version-of-google-apps_30.html)

---
article_id: e54a453cd98e83ffd978
source_content_hash: 56d07bf8a6d8075c3578a2428633221375f1fb492eda1478019c27c1560380b6
generated_at: '2026-11-16T12:59:16+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 56d07bf8a6d8075c3578
source_anchor: Version 3.2.25 of the Google Apps Connector for Blackberry Enterprise
  Server is now available for download
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:59:16+00:00'
  source_content_hash: 56d07bf8a6d8075c3578a2428633221375f1fb492eda1478019c27c1560380b6
  reading_scope: full_text
---

# Google Apps Connector for BlackBerry Enterprise Server 3.2.25 更新

博客介绍了 Google Apps Connector for BlackBerry Enterprise Server 3.2.25，新增在通过该连接器运行的 BlackBerry 设备上使用 Gmail “Send As”功能。启用方法是下载新版，并在 HKCU\Software\Google\Google Apps Sync\EmailSync 下创建 DWORD 键 SendAsEnabled，将值设为 1；博客同时提示 BlackBerry Enterprise Server 4.1.7 MR 3 的支持将于 7 月 2 日结束，建议规划升级到 5.0.2。

**阅读价值：**适用于需要在 BlackBerry 设备上指定 Gmail “Send As”用户名的 Google Apps 管理员，可按原文配置注册表键并规划服务器版本升级。

**证据与限制：**原文没有说明该功能的安全影响、设备兼容性、配置失败处理或升级后的实际结果；7 月 2 日支持结束提示未注明年份，且仅针对博客所述历史版本。

[原文](https://workspaceupdates.googleblog.com/2011/05/updated-version-of-google-apps_10.html)

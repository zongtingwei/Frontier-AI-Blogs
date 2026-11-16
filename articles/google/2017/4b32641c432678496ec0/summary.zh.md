---
article_id: 4b32641c432678496ec0
source_content_hash: 9788dbffff4a462b07ee246f65b6cd3da9d2cc21f2e2f0ac2f79a91561092d68
generated_at: '2026-11-16T12:53:44+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9788dbffff4a462b07ee
source_anchor: The new authentication flow requires users to authenticate via the
  default browser
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:44+00:00'
  source_content_hash: 9788dbffff4a462b07ee246f65b6cd3da9d2cc21f2e2f0ac2f79a91561092d68
  reading_scope: full_text
---

# 升级 Microsoft Office 的 Google Drive 插件

博客介绍 Google Drive for Microsoft Office 插件的新认证流程：用户必须通过系统默认浏览器完成认证，不再使用嵌入式 web-view。插件会自动更新；如果禁用了 Google Update 或环境不支持自动更新，管理员需部署版本1.7.17.0，并在2017年4月20日前完成升级，否则旧版本将无法登录。

**阅读价值：**管理员可据此检查自动更新策略、部署1.7.17.0，并提前避免 Office 用户因旧插件无法登录而中断 Google Drive 文件操作。

**证据与限制：**这是2017年的版本和截止日期说明；发布采用渐进式可见性，预计1至3天。该变更面向所有 G Suite 版本，但在禁止自动更新的环境中需要管理员操作。

[原文](https://workspaceupdates.googleblog.com/2017/03/upgrade-your-google-drive-plug-in-for.html)

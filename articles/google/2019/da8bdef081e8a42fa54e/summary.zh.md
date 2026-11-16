---
article_id: da8bdef081e8a42fa54e
source_content_hash: fd3e2fe38e11db3ec8262c9b2af456c0bd36d48eff129cfb3262a835d889a5a1
generated_at: '2026-11-16T12:49:40+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: fd3e2fe38e11db3ec826
source_anchor: after this date we’ll block new installs for unverified third-party
  apps that access Gmail data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:40+00:00'
  source_content_hash: fd3e2fe38e11db3ec8262c9b2af456c0bd36d48eff129cfb3262a835d889a5a1
  reading_scope: full_text
---

# 管理员须在 2019 年 7 月 8 日前处理访问 Gmail 数据的第三方应用

博客介绍了针对通过 G Suite API 和 OAuth2 访问 Gmail 数据的第三方应用的新要求。2019 年 7 月 8 日后，未验证且未被管理员明确信任的应用将阻止新用户安装；7 月 8 日前已安装的应用可继续使用，除非管理员进一步限制 API 访问。

**阅读价值：**管理员可借此盘点组织中的未验证应用，按需在 Admin console 的 API Permissions 中加入信任名单，并据此控制 Gmail 数据访问。

**证据与限制：**信任应用会允许其访问用户同意范围内、且被 API Permissions 限制的部分 G Suite 数据；Apps Script 和域内 App Maker 应用不在此次限制范围内。

[原文](https://workspaceupdates.googleblog.com/2019/06/third-party-apps-gmail-data.html)

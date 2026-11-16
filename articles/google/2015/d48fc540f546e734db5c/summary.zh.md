---
article_id: d48fc540f546e734db5c
source_content_hash: 31c4aa0cb1a7ce8377e1d652db9a2444acf867497cb2acee01f60ff477975add
generated_at: '2026-11-16T12:56:17+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 31c4aa0cb1a7ce8377e1
source_anchor: With the launch of Chrome 40 to the stable channel, we’ll no longer
  use the whitelist to allow certain NPAPI plugins
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:56:17+00:00'
  source_content_hash: 31c4aa0cb1a7ce8377e1d652db9a2444acf867497cb2acee01f60ff477975add
  reading_scope: full_text
---

# Chrome NPAPI 支持变更将影响 Google Talk 音频拨号

博客说明 Chrome 40 稳定版将取消对少数 NPAPI 插件的白名单默认放行，因此 Google Talk 用户进行音频通话时会看到插件被阻止提示，并需一次性批准。Chrome 41 将在每次浏览器加载时要求批准，Chrome 42 将默认禁用 NPAPI；届时 Talk 音频通话转由 Hangouts 拨号器处理，标准电话还需要启用 Google Voice。

**阅读价值：**使用 Google Talk 的管理员可提前通知用户处理插件批准，并评估迁移到无需插件的 Hangouts Chat。

**证据与限制：**这是2015年针对计划中的 Chrome 40、41、42 变化的历史说明；文中不保证相关产品、插件或拨号流程后来仍然存在。

[原文](https://workspaceupdates.googleblog.com/2015/01/upcoming-changes-to-npapi-support-in.html)

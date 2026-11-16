---
article_id: 8ac0807e16a02130a293
source_content_hash: 3670afccb3c4e97ee8d04d1c3d9083952edcdef62f7e7764135de66b6eb55d10
generated_at: '2026-11-16T11:33:24+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3670afccb3c4e97ee8d0
source_anchor: This change will reduce loading time when opening the app and does
  not change the Chat user interface.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:23+00:00'
  source_content_hash: 3670afccb3c4e97ee8d04d1c3d9083952edcdef62f7e7764135de66b6eb55d10
  reading_scope: full_text
---

# Google Chat 迁移网页地址及管理员适配要求

博客介绍 Google Chat 网页地址从 mail.google.com/chat 迁移至 chat.google.com，原有书签和链接仍可使用，界面不变，官方称可缩短加载时间。管理员和开发者需检查扩展兼容性，并更新网址访问控制、站点权限和桌面 PWA 强制安装列表；2026 年 2 月 11 日补充说明推出遇到延迟。

**阅读价值：**可用于制定地址迁移检查清单，排查扩展失效、权限遗漏及组织部署配置问题。

**证据与限制：**公告面向所有 Workspace 客户及个人账号；快速发布域原定自 2025 年 12 月 11 日延长推出，更新后的定期发布域时间为 2026 年 2 月下旬，具体日期未定，不能据此确认迁移完成。阻止 chat.google.com 也会导致 Gmail 和 Meet 内的 Chat 无法使用；文中无加载性能测试。

[原文](https://workspaceupdates.googleblog.com/2025/12/a-new-web-address-for-google-chat.html)

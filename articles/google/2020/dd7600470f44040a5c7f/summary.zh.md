---
article_id: dd7600470f44040a5c7f
source_content_hash: f80378d50d611bbd245cbfe9a04c0b4dbe61d68b3373cba8c1ae31d3bf02fb0c
generated_at: '2026-11-16T11:52:51+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f80378d50d611bbd245c
source_anchor: Google Chat will become the default chat application for your organization
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:49+00:00'
  source_content_hash: f80378d50d611bbd245cbfe9a04c0b4dbe61d68b3373cba8c1ae31d3bf02fb0c
  reading_scope: full_text
---

# G Suite管理员可通过“Chat preferred”设置将用户从经典Hangouts迁移至Google Chat

博客介绍管理员可在管理控制台启用“Chat preferred”设置，一次性将组织内所有用户从经典Hangouts迁移到Google Chat，并使Chat在网页版Gmail中可用。启用后除hangouts.google.com外的经典Hangouts应用将被禁用，用户被引导至chat.google.com或Chat移动应用；经典Hangouts机器人会通知未读群消息。该设置此前仅通过Chat加速过渡计划向少数客户开放，迁移时需为域名开启Google Chat，官方建议同时保留Chat与经典Hangouts以扩大Chat网络。

**阅读价值：**帮助管理员了解迁移入口、启用后的具体变化（Gmail内Chat界面、应用禁用范围、迁移粒度）及推荐做法；当时该设置默认关闭，支持域名级启用，OU级迁移“未来几周”推出；2020年6月2日起对快速和定期发布域名逐步推送，最长15天。

**证据与限制：**仅反映2020年6月时G Suite的功能与发布状态，当时一次启用会迁移整个域名的用户，不含此后功能演变；具体操作细节需查文中链接的帮助中心文档。

[原文](https://workspaceupdates.googleblog.com/2020/06/migrate-your-users-from-classic-hangouts-to-chat.html)

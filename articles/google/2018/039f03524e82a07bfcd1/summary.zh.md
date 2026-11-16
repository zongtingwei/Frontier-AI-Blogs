---
article_id: 039f03524e82a07bfcd1
source_content_hash: b5a8fa0e7f5d19a4bafbd3159c87fe1a6bb9a9b518e3a7715d77da58c55f241e
generated_at: '2026-11-16T12:43:07+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: b5a8fa0e7f5d19a4bafb
source_anchor: we’re removing the embedded contacts feature in Gmail
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:07+00:00'
  source_content_hash: b5a8fa0e7f5d19a4bafbd3159c87fe1a6bb9a9b518e3a7715d77da58c55f241e
  reading_scope: full_text
---

# Gmail 移除内嵌联系人入口，统一使用 Google Contacts

博客介绍当时从 Gmail 中移除左上角的内嵌联系人功能，新版 Gmail 已无此入口，旧版界面也将移除。此后用户需通过 contacts.google.com 或应用启动器访问 Contacts。由于不少客户曾关闭经典 Contacts Manager 但用户仍可经由旧版 Gmail 使用联系人，官方为所有 G Suite 域重新启用了经典 Contacts Manager 访问；已启用 Contacts preview 的域不受影响。官方建议迁移到 Contacts preview，并计划当年晚些时候增加委托功能。

**阅读价值：**管理员可了解联系人入口变化、经典 Contacts Manager 访问被重新启用的原因，以及强制关闭经典版的申请渠道和后果（用户将无法经浏览器访问 Contacts）。

**证据与限制：**为 2018 年公告；功能对等（如委托功能）当时仍在推进中，是否按计划完成文中未确认。

[原文](https://workspaceupdates.googleblog.com/2018/08/access-google-contacts.html)

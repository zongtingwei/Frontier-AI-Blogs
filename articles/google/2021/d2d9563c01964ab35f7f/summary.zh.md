---
article_id: d2d9563c01964ab35f7f
source_content_hash: c3f6fef421c08ecf09cce21863026b73901908def08694a78635719d30599bb4
generated_at: '2026-11-16T12:41:11+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c3f6fef421c08ecf09cc
source_anchor: Up to 1000 delegates may be configured as delegates for the purposes
  of setting up access control
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:11+00:00'
  source_content_hash: c3f6fef421c08ecf09cce21863026b73901908def08694a78635719d30599bb4
  reading_scope: full_text
---

# Gmail 委派上限从25扩展至1000

博客介绍 Gmail 委派数量上限从25扩展：最多可配置1000名代表用于设置访问控制，典型用法下最多40名代表可同时访问账号，重度使用（如脚本或扩展高频操作）会降低并发上限。同时通过 Contacts API 提供联系人委派的程序化管理，但联系人委派仍限每用户25名代表。

**阅读价值：**管理员和开发者可了解新委派上限、并发限制及 API 管理方式；博客仍建议销售或支持等高流量场景使用专用工单系统，Gmail 不用于替代工单系统。

**证据与限制：**面向 Google Workspace 和 G Suite 各版本，不含个人账号；2021年1月12日起最多15天逐步推出；并发上限受所有其他 Gmail 限制和政策约束。

[原文](https://workspaceupdates.googleblog.com/2021/01/expanding-gmail-delegate-limit-to-1000.html)

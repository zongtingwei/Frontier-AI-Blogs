---
article_id: 3d8a8e77bafef9f80905
source_content_hash: 4fb7b48f03d26f68420990c5accb0aa6e5de72e86902befb8e8b104a1d0efe3b
generated_at: '2026-11-16T12:44:59+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4fb7b48f03d26f684209
source_anchor: set up custom alerts for any of the following audit stream types
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:58+00:00'
  source_content_hash: 4fb7b48f03d26f68420990c5accb0aa6e5de72e86902befb8e8b104a1d0efe3b
  reading_scope: full_text
---

# Google Apps 管理员可自定义审计事件警报

博客介绍当时为 Google Apps 管理员推出的自定义警报功能，可在管理审计、令牌审计、日历审计、登录审计和 Drive 审计（仅限 Drive for Work 与 Education 版）五种审计流上设置警报。管理员可命名并定义触发事件、添加细化条件（如指定执行操作的用户名）并指定接收人，例如当某用户删除日历时触发警报；设置入口在报告页面的“Set Alert”按钮，“Manage alerts”页面可查看和编辑。Drive 事件警报可覆盖文档公开或共享权限变更等敏感操作。

**阅读价值：**帮助管理员按具体审计事件和条件配置安全警报，及时发现可疑登录或管理设置变更。

**证据与限制：**Drive 审计警报仅限 Drive for Work 和 Google Apps for Education 客户；为 2015 年功能说明，不涉及当前版本。

[原文](https://workspaceupdates.googleblog.com/2015/04/set-custom-alerts-on-audit-events-for.html)

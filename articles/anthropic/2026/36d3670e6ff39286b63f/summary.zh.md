---
article_id: 36d3670e6ff39286b63f
source_content_hash: 735c26c501222591e2d34663e66f6241a0662f47aa8086d32419a36a9df5fcc9
generated_at: '2026-12-04T12:15:48+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 735c26c501222591e2d3
source_anchor: Responses appear as they arrive and export as a CSV, with each person's
  email
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:47+00:00'
  source_content_hash: 735c26c501222591e2d34663e66f6241a0662f47aa8086d32419a36a9df5fcc9
  reading_scope: full_text
---

# Claude Enterprise 应用内调查正式上线

博客介绍，应用内调查当时已向 Claude Enterprise 正式开放，成员会在聊天回复后、Cowork 任务之间或 Claude Code 完成回复后看到简短卡片。默认问题关注价值，例如近期最有价值的用途，以及若次日失去访问权限，哪些工作会最先中断或变慢；管理员可修改或删除问题，并设置调查对象、时间和位置。回复实时显示，可连同每位成员邮箱导出为 CSV。

**阅读价值：**管理员可用简短、可配置的调查收集团队对 Claude 实际价值的反馈，并通过 CSV 导出整理回复和对应成员。

**证据与限制：**使用客户管理加密密钥的组织当时可启用调查，但 HIPAA 配置下不可用。回复包含成员邮箱，导出数据因此带有个人身份信息。

[原文](https://claude.com/changelog/in-app-surveys)

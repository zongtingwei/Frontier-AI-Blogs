---
article_id: 808c23f9f18916830427
source_content_hash: 4c84c7a2e54800bb3756d9c7c618e64032c552fc0677b02449a7bd5cc610b46a
generated_at: '2026-11-16T12:42:03+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4c84c7a2e54800bb3756
source_anchor: hide all attribution for shared mailboxes in your domain
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:02+00:00'
  source_content_hash: 4c84c7a2e54800bb3756d9c7c618e64032c552fc0677b02449a7bd5cc610b46a
  reading_scope: full_text
---

# Gmail 共享邮箱发件人署名显示新增控制选项

博客介绍 Gmail 为共享邮箱的“发件人署名”新增控制：最终用户可在 Gmail 设置中指定受托人代发邮件的邮件头包含哪些信息；管理员可在 Admin console（Apps > G Suite > Gmail > User settings > Mail Delegation）中按域或 OU 隐藏共享邮箱的全部署名，该设置会覆盖并禁用用户级设置。署名默认开启。

**阅读价值：**组织可按域、OU 或用户级别定制署名显示，例如高管助理代 CEO 发信时明示实际撰写者，或对 info@ 类客服邮箱对外隐藏内部发件人。

**证据与限制：**若管理员在域或 OU 层级隐藏署名，用户无法在 Gmail 中自行更改；默认设置为允许用户自定义并显示账户所有者与受托人。两类型域均自2020年1月7日起逐步发布（最多15天）。

[原文](https://workspaceupdates.googleblog.com/2020/01/sender-attribution-controls-gmail.html)

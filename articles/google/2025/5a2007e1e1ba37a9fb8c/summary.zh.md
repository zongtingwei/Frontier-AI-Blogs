---
article_id: 5a2007e1e1ba37a9fb8c
source_content_hash: d2acb1419cd7985b4eb0635e219d07309432926da7f6422b5930e56d1685df95
generated_at: '2026-11-16T11:34:32+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d2acb1419cd7985b4eb0
source_anchor: Recipients will receive a notification and can easily access the encrypted
  message via a guest account
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:30+00:00'
  source_content_hash: d2acb1419cd7985b4eb0635e219d07309432926da7f6422b5930e56d1685df95
  reading_scope: full_text
---

# Gmail 客户端加密支持向任意邮箱发送端到端加密邮件

博客介绍，Gmail 客户端加密用户当时可向任意收件人发送端到端加密邮件，包括使用其他邮件服务的收件人。收件人收到通知后，通过访客账户读取加密内容，无需交换密钥或使用专用软件；该功能自2025年9月30日起逐步推出，组织管理端默认关闭，可按组织单位或群组启用，而具有 Gmail 客户端加密访问权限的用户端默认开启。

**阅读价值：**为需要与外部邮箱交换加密信息的组织提供部署参考，明确收件人的访问流程和管理员启用层级。

**证据与限制：**当时仅适用于配有 Assured Controls 附加组件的 Workspace Enterprise Plus。原文是产品功能公告，未提供独立安全审计、攻击测试或实际部署工作量数据。

[原文](https://workspaceupdates.googleblog.com/2025/10/send-gmail-end-to-end-encrypted-emails-in-gmail.html)

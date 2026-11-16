---
article_id: 34696f8e27d3e23b13fa
source_content_hash: 0198410a5c49526716c16cd03b2ecdc7f3069b55e48e1f0d547a4db1c94a1063
generated_at: '2026-11-16T11:44:33+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 0198410a5c49526716c1
source_anchor: any recipient who is not able to receive encrypted messages will be
  denoted with a red chip
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:33+00:00'
  source_content_hash: 0198410a5c49526716c16cd03b2ecdc7f3069b55e48e1f0d547a4db1c94a1063
  reading_scope: full_text
---

# Gmail 客户端加密改进收件人和附件识别

Gmail 客户端加密新增两项提示：无法接收加密邮件的收件人会显示为红色标签，移除这些收件人后才能发送；收到加密邮件时，Gmail 会检查附件是否属于被拦截的文件类型，若属于则显示警告并禁止下载。

**阅读价值：**用户在撰写加密邮件时可以更早发现不兼容收件人，减少发送失败；收件人可在下载前识别被 Gmail 判定为可能传播病毒的附件类型。管理员可据此指导组织配置和用户操作。

**证据与限制：**功能需要管理员启用客户端加密，并仅适用于 Enterprise Plus、Education Plus 和 Education Standard。博客说明的是 Gmail 的文件类型拦截和兼容性提示，不代表对附件安全性或恶意程度进行了完整判断；该功能从 2023 年 6 月 30 日起逐步推出。

[原文](https://workspaceupdates.googleblog.com/2023/06/improvements-for-client-side-encryption.html)

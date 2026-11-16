---
article_id: 04d661426c1c82673a39
source_content_hash: 43a128338f7833440430b64918be1ba75c9d610aad1bf16735ff1a12efae36b4
generated_at: '2026-11-16T12:43:03+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 43a128338f7833440430
source_anchor: creating expiration dates or revoking previously sent messages, and
  removing options for recipients to forward, copy, print, and download
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:02+00:00'
  source_content_hash: 43a128338f7833440430b64918be1ba75c9d610aad1bf16735ff1a12efae36b4
  reading_scope: full_text
---

# Gmail 机密模式（beta）开放：为邮件内容增加保护

博客介绍 Gmail 机密模式（confidential mode）beta 程序开放给所有 G Suite 客户。该功能支持为邮件设置到期日期或随时撤销访问，通过内置信息权限管理（IRM）禁用转发、复制、打印和下载选项，还可要求接收者用短信验证码验证身份后查看邮件。管理员需在管理控制台中手动启用，默认关闭。

**阅读价值：**企业和用户可为敏感邮件设置过期时间、SMS 验证码及提前撤回访问，降低敏感信息被意外分享的风险。

**证据与限制：**博客明确说明机密模式不能阻止接收者截屏或拍照，接收者设备上的恶意程序仍可能复制或下载内容；Vault 对机密模式邮件的保留和检索有条件，接收邮件正文仅当发件人在本组织内时才可在 Vault 中访问。

[原文](https://workspaceupdates.googleblog.com/2019/03/keep-data-secure-with-gmail-confidential-mode-beta.html)

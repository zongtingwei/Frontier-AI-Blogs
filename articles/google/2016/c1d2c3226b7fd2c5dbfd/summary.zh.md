---
article_id: c1d2c3226b7fd2c5dbfd
source_content_hash: c8f0fec4fc4725e51997519f07321b059231f8d8e4836a636d3c9d601fc9849f
generated_at: '2026-11-16T12:43:55+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c8f0fec4fc4725e51997
source_anchor: we will disable both SSLv3 and RC4 support at Google's SMTP servers
  and on Gmail's web servers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:55+00:00'
  source_content_hash: c8f0fec4fc4725e51997519f07321b059231f8d8e4836a636d3c9d601fc9849f
  reading_scope: full_text
---

# Gmail SMTP 将于 2016 年 6 月 16 日后停用 SSLv3 与 RC4 支持

博客宣布 Google 将于 2016 年 6 月 16 日后在其 SMTP 服务器和 Gmail 网页服务器上停用 SSLv3 与 RC4 支持。文中引用 IETF 文件说明 SSLv3 已过时多年、RC4 已遭多项攻击且两者均被要求停止使用。变更后，仍使用 SSLv3 和 RC4 的服务器将无法与 Google 的 SMTP 服务器收发邮件。

**阅读价值：**管理员可据此排查仍在使用旧协议的系统，如入站/出站网关、第三方邮件发送系统和 SMTP relay，并参考安全博客建议升级到现代 TLS 配置。

**证据与限制：**为 2016 年公告，针对当时 Google Apps 环境；大部分 Google Apps 组织当时已停用旧协议，具体迁移步骤需参考文中链接的安全博客原文。

[原文](https://workspaceupdates.googleblog.com/2016/05/disabling-support-for-sslv3-and-rc4-for.html)

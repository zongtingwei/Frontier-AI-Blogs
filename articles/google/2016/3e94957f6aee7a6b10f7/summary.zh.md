---
article_id: 3e94957f6aee7a6b10f7
source_content_hash: 6145c2ff24a958c50715dbbc77b786e0e59d883ac0dadbf84965c0477a4df04d
generated_at: '2026-11-16T12:44:08+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6145c2ff24a958c50715
source_anchor: Gmail IMAP/POP will follow suit and no longer support SSLv3 and RC4
  connections after June 16, 2016
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:06+00:00'
  source_content_hash: 6145c2ff24a958c50715dbbc77b786e0e59d883ac0dadbf84965c0477a4df04d
  reading_scope: full_text
---

# Gmail IMAP/POP 将于2016年6月16日后逐步停用 SSLv3 和 RC4 支持

博客介绍继 SMTP 端停用后，Gmail IMAP/POP 自2016年6月16日起将逐步不再支持 SSLv3 和 RC4 连接，完整限制可能超过30天。多数邮件客户端已优先使用现代 TLS 连接，受影响用户有限；仅支持 SSLv3 和 RC4 的客户端需更新为推荐的 TLS 配置，否则用户可能短时间出现连接错误。官方还计划逐步在整个 Google 范围内弃用 SSLv3 和 RC4。

**阅读价值：**提醒依赖 IMAP/POP 的管理员检查邮件客户端加密配置，及时升级到推荐的 TLS 标准，避免上线后连接中断。

**证据与限制：**内容为2016年官方发布信息，采用渐进式上线（可能超过30天）；仅影响使用 SSLv3/RC4 连接 IMAP/POP 的客户端；行动要求仅针对使用不安全连接的域名。

[原文](https://workspaceupdates.googleblog.com/2016/06/gradually-disabling-support-for-sslv3.html)

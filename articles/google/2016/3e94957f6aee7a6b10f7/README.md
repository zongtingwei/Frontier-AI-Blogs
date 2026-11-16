# Gmail IMAP/POP 将于2016年6月16日后逐步停用 SSLv3 和 RC4 支持

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-06-06

博客介绍继 SMTP 端停用后，Gmail IMAP/POP 自2016年6月16日起将逐步不再支持 SSLv3 和 RC4 连接，完整限制可能超过30天。多数邮件客户端已优先使用现代 TLS 连接，受影响用户有限；仅支持 SSLv3 和 RC4 的客户端需更新为推荐的 TLS 配置，否则用户可能短时间出现连接错误。官方还计划逐步在整个 Google 范围内弃用 SSLv3 和 RC4。

### 用途

提醒依赖 IMAP/POP 的管理员检查邮件客户端加密配置，及时升级到推荐的 TLS 标准，避免上线后连接中断。

### 证据与限制

内容为2016年官方发布信息，采用渐进式上线（可能超过30天）；仅影响使用 SSLv3/RC4 连接 IMAP/POP 的客户端；行动要求仅针对使用不安全连接的域名。

[原文](https://workspaceupdates.googleblog.com/2016/06/gradually-disabling-support-for-sslv3.html)

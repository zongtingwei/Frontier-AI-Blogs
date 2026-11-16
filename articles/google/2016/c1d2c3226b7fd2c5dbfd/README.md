# Gmail SMTP 将于 2016 年 6 月 16 日后停用 SSLv3 与 RC4 支持

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-05-16

博客宣布 Google 将于 2016 年 6 月 16 日后在其 SMTP 服务器和 Gmail 网页服务器上停用 SSLv3 与 RC4 支持。文中引用 IETF 文件说明 SSLv3 已过时多年、RC4 已遭多项攻击且两者均被要求停止使用。变更后，仍使用 SSLv3 和 RC4 的服务器将无法与 Google 的 SMTP 服务器收发邮件。

### 用途

管理员可据此排查仍在使用旧协议的系统，如入站/出站网关、第三方邮件发送系统和 SMTP relay，并参考安全博客建议升级到现代 TLS 配置。

### 证据与限制

为 2016 年公告，针对当时 Google Apps 环境；大部分 Google Apps 组织当时已停用旧协议，具体迁移步骤需参考文中链接的安全博客原文。

[原文](https://workspaceupdates.googleblog.com/2016/05/disabling-support-for-sslv3-and-rc4-for.html)

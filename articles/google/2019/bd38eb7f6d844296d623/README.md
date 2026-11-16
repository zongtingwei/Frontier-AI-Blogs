# Gmail 以 MTA-STS 标准增强邮件安全

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-04-10

博客介绍 Gmail 以 beta 形式开始强制执行 SMTP MTA Strict Transport Security（MTA-STS，RFC 8461），要求邮件传输中的认证检查与良好加密，用于防范普遍监控和中间人攻击。G Suite 管理员可在 DNS 中为收信配置 MTA-STS 策略，安全中心（限 Enterprise 版）会提供策略建议；Gmail 强制执行后恶意拦截邮件将退回，对端策略配置错误也可能导致退信。

### 用途

指导管理员理解 MTA-STS 的作用、潜在退信原因及配置方法，并建议通信方同样部署该策略。

### 证据与限制

域级 MTA-STS 策略默认关闭，需自行启用；安全中心建议仅限 G Suite Enterprise 与 Enterprise for Education；当时处于 beta 强制阶段。

[原文](https://workspaceupdates.googleblog.com/2019/04/gmail-making-email-more-secure-with-mta-sts.html)

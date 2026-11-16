# Gmail 安全沙箱 beta：邮件附件深度恶意软件扫描

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-04-10

博客介绍 Gmail Security Sandbox beta，会在邮件投递前把附件放入隔离环境中虚拟执行，并分析其对操作系统的副作用，以识别未知恶意软件、嵌入式脚本和零日威胁。管理员可按组织单位配置触发深度扫描和隔离规则；检测到的恶意软件默认进入垃圾邮件，也可改为隔离，并在 G Suite Security Center 中查看报告。受影响邮件的投递可能因扫描延迟数分钟。

### 用途

适合需要在传统检测之外，对附件宏、JavaScript 或其他可能携带复杂恶意行为的邮件增加投递前检查的管理员。

### 证据与限制

这是当时的 beta 功能，默认关闭，仅适用于 G Suite Enterprise 和 G Suite Enterprise for Education。文章没有给出检测率、误报率、扫描耗时分布或对邮件投递影响的量化结果。

[原文](https://workspaceupdates.googleblog.com/2019/04/gmail-security-sandbox-advanced-malware-protection.html)

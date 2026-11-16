# Gmail Beta 数据保护规则

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-04-26

博客介绍 Gmail 首先以 Beta 形式提供数据丢失防护规则，可扫描邮件正文、标题、头信息及附件，并使用预定义或自定义检测器识别敏感信息。违规邮件可被阻止、隔离待审或仅记录审计事件；规则可按域、组织部门或群组配置，并在 Alert Center、安全信息中心和调查工具中追踪。

### 用途

适合管理员在 Gmail、Drive 和 Chat 中统一设计敏感数据策略，先用 Audit only 观察规则影响，再决定是否阻止或隔离邮件，并开展事件调查。

### 证据与限制

功能当时仅向指定 Enterprise、Education、Frontline 和 Cloud Identity Premium 客户开放，处于 Beta，采用异步扫描；博客说明的同步发送时扫描尚在开发中。

[原文](https://workspaceupdates.googleblog.com/2024/04/gmail-data-protection-rules-beta.html)

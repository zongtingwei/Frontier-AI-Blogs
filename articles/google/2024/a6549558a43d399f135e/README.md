# Gmail DLP 改为即时执行并支持警告

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-10-03

博客介绍 Gmail 数据丢失防护开放测试版的同步 DLP：邮件离开收件箱前即检查适用规则并提示风险，而不是发送后才评估。新增“警告”动作允许用户根据风险判断继续发送，邮件离开邮箱后仍会再次异步扫描；管理员还可定制提示信息。

### 用途

适合组织在发送敏感内容前提供即时拦截或提醒，并通过审核、隔离和审计规则细化邮件外发流程。

### 证据与限制

该功能当时仍为面向部分客户的开放测试版，规则和可用版本受 Workspace 版本限制；自动转发、定时发送及非 Gmail 客户端邮件仍依赖离开邮箱后的异步扫描，警告操作也会通知管理员。

[原文](https://workspaceupdates.googleblog.com/2024/10/gmail-data-loss-prevention-enforcement-is-now-instantaneous.html)

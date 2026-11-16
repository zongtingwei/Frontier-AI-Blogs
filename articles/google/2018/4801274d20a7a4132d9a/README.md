# Email Settings API 将于 2019 年 10 月 16 日关闭

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-10-10

Google 重申 Admin SDK 中的 Email Settings API 将于 2019 年 10 月 16 日停用，届时所有请求都会失败，并建议迁移到 Gmail API。Gmail API 已替代大多数端点，包括 Gmail 代理设置；Web Clips 和 General Settings 当时没有替代方案，Language Settings 的替代方案计划于 2019 年第一季度推出。

### 用途

维护旧版管理集成的开发者可依据迁移指南改用 Gmail API，提前识别仍依赖已弃用端点的自动化任务。

### 证据与限制

博客明确指出 Web Clips 和 General Settings 没有 Gmail API 替代方案，Language Settings 仅是计划中的替代功能；这些安排属于当时的官方报告。

[原文](https://workspaceupdates.googleblog.com/2018/10/email-settings-api-shutdown.html)

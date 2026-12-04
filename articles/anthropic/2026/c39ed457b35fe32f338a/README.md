# 1Password 审批 Claude 浏览器任务登录

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-16

博客介绍，Claude 当时在浏览器任务中可使用用户的 1Password 登录信息，避免任务停在登录页。遇到登录时，1Password 显示所请求的项目，用户可通过生物识别批准、更换或拒绝；登录信息或一次性验证码在 Claude 视野之外填写，访问权限随任务结束。

### 用途

在减少登录中断的同时，让用户保留逐项授权控制，并降低凭据直接暴露给 Claude 的范围；连接入口为设置中的 Connectors。

### 证据与限制

该集成当时是 macOS 版 Claude Desktop 配合 Claude in Chrome 的测试功能，面向 Pro、Max、Team 和 Enterprise；还需安装并设置所需应用和扩展，团队及企业套餐须先由 Owner 或 Primary Owner 启用。

[原文](https://claude.com/changelog/1password-for-claude)

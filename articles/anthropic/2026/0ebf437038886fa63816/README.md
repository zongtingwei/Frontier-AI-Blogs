# 插件可在成员登录 Claude 时自动连接

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-03

博客介绍，符合条件的 Team 和 Enterprise 计划管理员当时可只配置一次插件，即使没有身份提供商，邮箱匹配的成员登录 Claude 时也会自动连接。连接只检查组织成员身份并按邮箱匹配，不检查 SSO、MFA 或应用自身登录规则；成员离职后 Claude 停止为其登录，但服务已授予的访问会持续至过期，邮箱复用前还须从该服务移除成员。设置时需在 Managed authorization 下选择 Claude-issued，再由所连应用的管理者将签发方 URL 添加为受信任签发方。

### 用途

可集中减少成员逐项连接插件的操作，同时为离职撤权和邮箱复用提供明确检查步骤。

### 证据与限制

自动连接当时为测试版，仅适用于提供商支持该功能的连接器，且不验证 SSO、MFA 或应用登录规则；已有授权不会随离职立即撤销。插件开发者可另行添加支持。

[原文](https://claude.com/changelog/plugins-auto-connect-at-login)

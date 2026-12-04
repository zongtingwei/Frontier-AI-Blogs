# Claude Code 云环境支持网络密钥

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-14

博客介绍，用户可在 Anthropic 托管的 Claude Code 云环境中将 API 密钥或令牌存为网络密钥，会话中的 Claude 调用 API 时无需看到密钥。请求离开会话虚拟机后，Anthropic 的代理仅向已列出的主机请求添加密钥，使其不进入虚拟机。环境变量仍可使用，但环境使用者能够读取；该功能当时在 Pro、Max、Ultra 和 Team 计划正式提供，Enterprise 由 Owner 添加。

### 用途

适合为云端编码会话配置第三方 API 访问，并在仍依赖环境变量的流程之外增加一种避免密钥进入虚拟机的选项。

### 证据与限制

密钥只会添加到发往已列出主机的请求；可用范围受托管云环境、订阅计划和管理员权限限制，并不取代对环境变量读取权限的管理。

[原文](https://claude.com/changelog/network-secrets-for-claude-code)

---
article_id: cd0840a39c2cdc292d74
source_content_hash: 26df1e16e6bbe28b82991c7ea42daa778aef8dc4b01a443ef2e91469a6ac3450
generated_at: '2026-12-04T12:16:34+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 26df1e16e6bbe28b8299
source_anchor: After a request leaves the session's virtual machine
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:34+00:00'
  source_content_hash: 26df1e16e6bbe28b82991c7ea42daa778aef8dc4b01a443ef2e91469a6ac3450
  reading_scope: full_text
---

# Claude Code 云环境支持网络密钥

博客介绍，用户可在 Anthropic 托管的 Claude Code 云环境中将 API 密钥或令牌存为网络密钥，会话中的 Claude 调用 API 时无需看到密钥。请求离开会话虚拟机后，Anthropic 的代理仅向已列出的主机请求添加密钥，使其不进入虚拟机。环境变量仍可使用，但环境使用者能够读取；该功能当时在 Pro、Max、Ultra 和 Team 计划正式提供，Enterprise 由 Owner 添加。

**阅读价值：**适合为云端编码会话配置第三方 API 访问，并在仍依赖环境变量的流程之外增加一种避免密钥进入虚拟机的选项。

**证据与限制：**密钥只会添加到发往已列出主机的请求；可用范围受托管云环境、订阅计划和管理员权限限制，并不取代对环境变量读取权限的管理。

[原文](https://claude.com/changelog/network-secrets-for-claude-code)

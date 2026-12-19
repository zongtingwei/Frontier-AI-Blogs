---
article_id: a60927c0fbd62649557b
source_content_hash: 8444c501d15fd33d7979ac110eb95fe6bb1a64298be4699d99f80ebe51427621
generated_at: '2026-12-19T06:29:43+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 8444c501d15fd33d7979
source_anchor: The proxy runs in your network, but some session data still reaches
  Anthropic
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:43+00:00'
  source_content_hash: 8444c501d15fd33d7979ac110eb95fe6bb1a64298be4699d99f80ebe51427621
  reading_scope: full_text
---

# Claude Code 自托管 Agent Proxy 推出 beta

博客介绍，自托管 Agent Proxy 是可部署在企业网络内的 Linux 程序，位于自托管 Claude Code 会话与其调用的服务之间；它通过 Anthropic 服务器检查每个请求，并向获准请求添加用户凭据。该代理当时面向在自托管 runner 上运行 Claude Code 的符合条件 Team、Enterprise 组织提供 beta，使用前需配置 Claude Tag。

**阅读价值：**为自托管 Claude Code 的集中请求检查和凭据注入提供部署路径，同时提示管理员在采用前核对数据外流范围及网络隔离要求。

**证据与限制：**代理虽在本地网络运行，部分会话数据仍会发送到 Anthropic，请求详情可能含 cookie 或 API 密钥。若未用网络规则把 runner 限制为只能经代理访问，会话仍可直连其他主机。

[原文](https://claude.com/changelog/proxy-for-self-hosted-claude-code)

---
article_id: c01ab1ab932c1aac122c
source_content_hash: db4a2d5b191320ac59b8ecb2c029d3ae8ce49f2b71d71c41c664906291ba906b
generated_at: '2026-12-04T12:16:58+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: db4a2d5b191320ac59b8
source_anchor: The auto mode classifier uses a small number of extra tokens per tool
  call.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:58+00:00'
  source_content_hash: db4a2d5b191320ac59b8ecb2c029d3ae8ce49f2b71d71c41c664906291ba906b
  reading_scope: full_text
---

# Claude Code 将 auto mode 设为默认

自8月14日起，Pro、Max 和 Team 套餐的新 Claude Code 会话默认采用 auto mode；已固定默认设置者不受影响，自行选择其他默认模式者可能收到一次性切换询问。分类器每次工具调用会消耗少量额外 tokens，官方自8月7日起不再向上述套餐用户收取这部分开销。Enterprise、Claude API、AWS 上的 Claude Platform、Amazon Bedrock、Google Cloud 和 Microsoft Foundry 仍为可选启用，Enterprise 管理员可通过托管设置设为默认。

**阅读价值：**便于判断新会话的默认权限模式及既有设置是否保留，并核对分类器开销政策和不同部署渠道的启用方式。

**证据与限制：**公告未注明年份、额外 tokens 的具体数量或分类器效果；默认变化不覆盖所列 Enterprise 与云平台渠道，已固定默认设置的用户也不受影响。

[原文](https://claude.com/changelog/claude-code-auto-mode-default)

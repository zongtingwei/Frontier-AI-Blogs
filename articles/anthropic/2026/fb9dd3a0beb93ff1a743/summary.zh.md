---
article_id: fb9dd3a0beb93ff1a743
source_content_hash: 2ee61c233f1daefdb03901d854b7610650d8bff3d20d7598460ee73f12293f61
generated_at: '2026-12-04T12:17:27+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 2ee61c233f1daefdb039
source_anchor: tool execution and the files it uses run in an environment
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:27+00:00'
  source_content_hash: 2ee61c233f1daefdb03901d854b7610650d8bff3d20d7598460ee73f12293f61
  reading_scope: full_text
---

# Claude Managed Agents 支持自托管工具执行沙箱

博客介绍，Claude Managed Agents 当时可在用户控制的沙箱中运行工具，而非使用 Anthropic 基础设施执行；工具及其使用的文件运行在用户配置的环境中，但代理循环仍留在 Anthropic 基础设施上。沙箱可部署在自有基础设施，或由 Cloudflare、Daytona、Modal、Vercel 等托管服务商处理计算和隔离；该功能当时为公开测试版，可从 Claude Console 的 Environments 页面创建。

**阅读价值：**团队可在保持托管代理循环的同时，自行选择工具执行环境及其计算和隔离方式。

**证据与限制：**当时处于公开测试阶段，且代理循环并非自托管；博客未提供性能、安全评估或具体配置步骤。

[原文](https://claude.com/changelog/managed-agents-self-hosted-sandboxes)

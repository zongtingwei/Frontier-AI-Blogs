---
article_id: 11719dc84035b5480ae7
source_content_hash: 9ac8ae6c627e932313862768bd55216f19bf24736604fc0998fd30757e615899
generated_at: '2026-12-13T12:35:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9ac8ae6c627e93231386
source_anchor: The harness that calls Claude runs separately from the sandbox where
  code executes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:02+00:00'
  source_content_hash: 9ac8ae6c627e932313862768bd55216f19bf24736604fc0998fd30757e615899
  reading_scope: full_text
---

# Claude Managed Agents：面向生产的智能体构建与部署方案

博客介绍 Anthropic 推出的 Claude Managed Agents，这是一套用于构建和部署生产级智能体的可组合 API。其核心架构将调用 Claude 的智能体 harness 与执行代码的沙箱解耦，通过 append-only 事件日志（session）连接两者，并配套 Vaults 凭据管理、会话持久化与可观测性。官方测试称该架构使首 token 延迟在中位数（p50）降低约 60%，最慢场景（p95）降低超过 90%；客户案例包括 Notion、Rakuten、Sentry、Asana 和 Atlassian。

**阅读价值：**帮助开发团队理解从 API 到 Agent SDK 再到 Managed Agents 的架构演进，以及在生产环境中部署智能体时需处理的主机托管、会话管理、执行隔离、凭据安全和可观测性问题；可据此评估是否将 harness 维护外包给托管服务，并了解自托管沙箱、MCP tunnels 和 Vault 等配置选项。

**证据与限制：**延迟数据来自 Anthropic 自身测试，客户效率表述（如 Notion 将约十二小时工作缩至二十分钟）属企业自报，未经独立验证；博客为产品介绍，未提供第三方评测或跨模型对比细节。

[原文](https://claude.com/resources/articles/building-with-claude-managed-agents)

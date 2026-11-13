---
article_id: 92140fd9b4c9af6917f3
source_content_hash: ec5c3c2c2d4b0407d819c71a646e093d47677da3d602d9d1367ab06d92a79bff
generated_at: '2026-11-13T07:00:27+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b58e1abb0518e7
source_anchor: group tools around intent, so the agent can accomplish a task in a
  couple of calls
validation: schema, Chinese text, exact source anchor, source version
---

# 使用 MCP 将代理接入生产系统

文章比较直接 API、CLI 和 MCP 的集成取舍，主张远程 MCP 适合需要跨客户端、认证与云端运行的生产代理。工程建议包括按任务意图组织工具、大规模接口采用沙箱代码编排、按需加载工具定义，以及用程序处理工具结果；文章还讨论交互界面、标准化授权和技能配套，并报告内部测试中的上下文与令牌节省。

**阅读价值：**为服务提供方设计 MCP 接口、为客户端控制上下文开销提供具体参考，也帮助判断何时保留 API 或 CLI 更合适。

**证据与限制：**这是基于厂商实践的架构建议；工具定义令牌减少85%以上、复杂流程令牌减少约37%均来自特定测试，不代表所有工作负载的收益，部分扩展当时仍在推进。

[原文](https://claude.com/resources/articles/building-agents-that-reach-production-systems-with-mcp)

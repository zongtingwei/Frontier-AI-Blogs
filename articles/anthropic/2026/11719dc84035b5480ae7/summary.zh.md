---
article_id: 11719dc84035b5480ae7
source_content_hash: 4f46039b0bf7b68492cc8fdf6c688766ba4b5077f49cfcb38057142af1c207f3
generated_at: '2026-11-13T06:53:16+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0fb0216d02bcd9
source_anchor: The harness that calls Claude runs separately from the sandbox where
  code executes,
validation: schema, Chinese text, exact source anchor, source version
---

# 智能体开发接口的演进：使用 Claude Managed Agents 构建生产应用

文章回顾从单轮 API、自建执行循环到 Agent SDK 和 Claude Managed Agents 的演进，重点解释生产部署中的状态、扩缩容、凭据和可观测性问题。Managed Agents 将智能体控制逻辑与代码执行沙箱分离，以持久事件日志连接两者，并提供凭据保管、会话恢复及自托管沙箱等能力。官方内部测试称，该架构让首个 token 延迟在 p50 降低约60%、p95 降低超过90%，并列举客户上线案例。

**阅读价值：**可用于比较自建执行循环、使用 SDK 与采用托管服务的工程取舍，理解凭据隔离、可恢复会话及私有网络工具接入的设计方式。

**证据与限制：**延迟数据属于官方内部测试，文中未给出完整基准配置；客户节时与上线速度是案例陈述。自托管沙箱控制代码执行位置，不代表模型推理也在客户环境内；凭据隔离也不等于消除所有安全风险。

[原文](https://claude.com/resources/articles/building-with-claude-managed-agents)

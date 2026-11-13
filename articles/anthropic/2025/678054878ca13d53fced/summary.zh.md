---
article_id: 678054878ca13d53fced
source_content_hash: 288e58c789c3f9be7f32ca37e381f456b9544def9dd243e04ddfc60f5d52b084
generated_at: '2026-11-13T07:11:01+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 146cc4754cdccf
source_anchor: The key insight here was finding a way for agents to quickly understand
  the state of work
validation: schema, Chinese text, exact source anchor, source version
---

# 让长时间运行的智能体跨会话持续推进任务

文章针对编程智能体跨上下文窗口时容易丢失进度、一次承担过多任务或过早宣布完成的问题，提出初始化与后续编码两阶段运行框架。首次会话建立功能清单、启动脚本、进度文件和初始 Git 提交，后续会话逐项推进功能并留下结构化交接记录。团队还强调先检查已有功能，再通过浏览器进行端到端验证，以减少代码已修改却实际不可用的情况。

**阅读价值：**为长任务智能体设计持久状态、任务拆分、会话交接和完成验收提供具体工程参考，尤其适用于多轮开发全栈网页应用。

**证据与限制：**这是针对网页应用开发的一组实验性方案，未证明适用于所有领域；浏览器工具与视觉能力仍会漏检问题，多智能体架构是否更优也尚未确定。

[原文](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

---
article_id: 8620f2870bf5989585d5
source_content_hash: c59b055c19f815c3ab79d027fe2c922a80af0a15e8a0b5a4a9365c919f346a1d
generated_at: '2026-11-13T06:57:13+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 969ba134dac8cf
source_anchor: A separate grader evaluates the output against your criteria in its
  own context window
validation: schema, Chinese text, exact source anchor, source version
---

# Claude Managed Agents 更新：dreaming、成果评估与多智能体编排

文章介绍 Managed Agents 的 dreaming，通过定期回顾会话与记忆提炼共性、整理记忆，可自动更新或先由用户审查。Outcomes 让独立评分器按量规反馈并推动返工，多智能体编排则由主智能体拆解任务、分派专家并共享文件系统，配合 webhook 通知完成情况。官方内部测试报告 outcomes 提高部分任务成功率；当时 dreaming 为研究预览，outcomes、多智能体编排和记忆为公开测试。

**阅读价值：**为需要跨会话积累经验、按明确标准验收成果及并行处理复杂工作的团队，提供记忆维护、质量反馈和任务分工的架构参考。

**证据与限制：**效果数字来自官方内部基准或客户测试，测试细节有限，不能直接外推至其他任务；dreaming 的改进机制是整理会话记忆，文中未称其会更新模型权重。

[原文](https://claude.com/resources/articles/new-in-claude-managed-agents)

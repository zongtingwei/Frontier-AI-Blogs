---
article_id: 5249d44c69737ef136b3
source_content_hash: a45299241fa8a0a0b8b0f913b5520b5faef949a8563505bf906be4230b992c33
generated_at: '2026-11-13T06:46:40+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 80f3539cbaa39c
source_anchor: instead of producing application code, agents produce specifications.
  The kernel reads each specification
validation: schema, Chinese text, exact source anchor, source version
---

# Datadog 如何为 Claude Code 构建“通用机床”

文章介绍 Datadog 的 Temper：让智能体生成规格，由确定性内核验证并执行，使控制逻辑成为可检查、可复用的组件。每项能力以行为、数据和授权三类契约描述，加载前经过符号推理、穷尽状态探索、确定性模拟和随机属性测试。团队将其用于 Helix 的智能体管理、开发工具衔接及控制接口，试图解决代码生成加速后出现的验证与生产协调瓶颈。

**阅读价值：**为智能体基础设施提供架构参考：显式定义状态机与权限，将验证放在模型之外，并让验证对象与执行对象保持一致。

**证据与限制：**属于 Datadog 的工程案例，未提供独立验证或广泛适用性测试；Helix 当时仍在推进生产上线，成本优势是观察到的潜力，不能视为已兑现收益。

[原文](https://claude.com/resources/articles/how-datadog-built-a-universal-machine-tool-for-claude-code)

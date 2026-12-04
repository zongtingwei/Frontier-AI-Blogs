---
article_id: 9d3abd60c14658c51a97
source_content_hash: 71271b9fa3c3ca10a761223ebc2fd7f3752ce775ca77d959bcea6390cc221d4e
generated_at: '2026-12-04T12:16:01+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 71271b9fa3c3ca10a761
source_anchor: a tool call that would have waited for you is denied while the turn
  continues
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:01+00:00'
  source_content_hash: 71271b9fa3c3ca10a761223ebc2fd7f3752ce775ca77d959bcea6390cc221d4e
  reading_scope: full_text
---

# Claude Code 可拒绝权限请求并继续无人值守运行

博客介绍，将 `permissions.denyInsteadOfPrompting` 设为 `true` 后，原本会等待用户确认的权限工具调用会被拒绝，当前轮次继续执行；与 auto mode 配合时，任何仍需提示的调用都会被拒绝，避免无人值守会话停在权限提示处。该功能从 Claude Code 2.1.319 起支持终端、`-p` 运行、VS Code 扩展、本地桌面会话、subagents 和 agent teams，可由用户设置或组织通过 managed settings 设置，仓库不能代为设置。它还会移除 Claude 的提问和计划工具，因此需要 Claude 主动询问时应保持关闭。

**阅读价值：**适合为无人值守自动化配置“拒绝并继续”的权限策略，避免长任务因等待人工确认而中断，同时明确个人与组织的配置边界。

**证据与限制：**该设置会拒绝原本需要提示的调用，并禁用提问和计划工具，不适合依赖交互澄清或计划确认的流程；需要 Claude Code 2.1.319 或更高版本，且不能由仓库配置。

[原文](https://claude.com/changelog/claude-code-deny-instead-of-prompting)

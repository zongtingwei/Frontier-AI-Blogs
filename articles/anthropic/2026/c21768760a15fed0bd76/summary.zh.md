---
article_id: c21768760a15fed0bd76
source_content_hash: 20d9b1ef43564a62cb9c6acc54d8761ece17fb77e62ccbbc7d12b772cc0b0bbb
generated_at: '2026-12-04T12:15:55+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 20d9b1ef43564a62cb9c
source_anchor: PR Steward works on failing checks, merge conflicts, and review feedback
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:55+00:00'
  source_content_hash: 20d9b1ef43564a62cb9c6acc54d8761ece17fb77e62ccbbc7d12b772cc0b0bbb
  reading_scope: full_text
---

# Claude Ship 公测：拉取请求代理与审批策略

博客介绍，Claude Ship 当时面向 Team 和 Enterprise 套餐的 GitHub 仓库开放，由已正式可用的 Code Review 及公测代理 PR Steward、Claude Approvals 组成。PR Steward 处理失败检查、合并冲突和评审意见，设计上不批准或合并拉取请求；Claude Approvals 按仓库内团队编写的策略文件，仅批准策略允许的变更。管理员按仓库启用前两项，审批策略合入默认分支后启动；观察模式只报告策略将作出的决定。

**阅读价值：**可供团队设计仓库审批策略、观察模式试运行和分支规则，并评估 /ship 在 Claude Code 中创建拉取请求、评审及处理反馈和失败检查的工作流。

**证据与限制：**最终能否合并由设置和 GitHub 分支规则决定，策略与规则允许时无需人工评审。代理按 token 经用量额度单独计费，观察模式也收费；PR Steward 未设限额前无独立支出上限，策略可在 Code Review 关闭时启动收费评审，关闭用量额度不会停止已开启代理。零数据保留、HIPAA 配置或客户管理密钥组织不能使用代理，FERPA 或 Access Transparency 组织不能启动 Approvals。/ship 当时正陆续发布，会话保持打开时工作，原生 Windows 不支持监控，并计入普通 Claude Code 用量；Owner 可关闭 Approvals。

[原文](https://claude.com/changelog/claude-ship-unblocks-pull-requests)

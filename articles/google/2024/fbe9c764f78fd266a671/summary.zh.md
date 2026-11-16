---
article_id: fbe9c764f78fd266a671
source_content_hash: d50e00d0e75b33d3342df306ac349b6a34b7534a661ff2d6416c33ec51cc0e84
generated_at: '2026-11-16T11:42:25+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d50e00d0e75b33d3342d
source_anchor: Multi-party approvals will be required for the following settings
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:25+00:00'
  source_content_hash: d50e00d0e75b33d3342df306ac349b6a34b7534a661ff2d6416c33ec51cc0e84
  reading_scope: full_text
---

# 用多方审批保护敏感管理员操作

Google 推出 multi-party approvals，要求一名管理员发起敏感设置变更后，由另一名超级管理员审批。受保护设置包括两步验证、账户恢复、Advanced Protection、Google session control、Login Challenges 和 Passwordless（测试版）；审批人可查看影响范围及变更前后配置，批准后操作会自动执行。

**阅读价值：**拥有多个超级管理员的组织可为高风险身份和登录设置增加复核环节，降低未经授权或误操作变更的可能性。

**证据与限制：**该功能默认关闭，仅适用于符合条件且拥有至少两个超级管理员的 Workspace 版本；公告称2024年4月9日开始扩展推出，可能超过15天。

[原文](https://workspaceupdates.googleblog.com/2024/04/multi-party-approvals-for-sensitive-admin-actions.html)

---
article_id: dde2d19b4466ceb525f3
source_content_hash: 3806ef231e72fabba261256c345875f7b31ef9e526998ac5f1f797e34bedb20e
generated_at: '2026-11-13T06:24:08+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: aecf4240ac9a0e
source_anchor: The API does not log inference activities, such as user interactions
  with the model or model activities.
validation: schema, Chinese text, exact source anchor, source version
---

# 通过 Compliance API 审计 Claude Platform 活动

文章介绍当时 Claude Platform 的 Compliance API，管理员可按时间、用户或 API 密钥获取组织审计日志，并接入现有合规系统。日志覆盖访问权限与配置变更、登录退出，以及文件和技能等资源操作，但不记录用户与模型的交互或模型活动。功能需联系客户团队启用，日志从启用时开始积累，也可在同一父组织下汇总平台与 Enterprise 活动。

**阅读价值：**适合安全和合规团队规划日志接入、事件筛选及组织级审计，提前明确可观测范围和启用时间。

**证据与限制：**不提供启用前的历史记录，也不包含推理活动；获取审计日志本身不等于满足特定行业的全部合规要求。

[原文](https://claude.com/resources/articles/claude-platform-compliance-api)

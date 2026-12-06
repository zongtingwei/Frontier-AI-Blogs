---
article_id: 586c4134752a72fb83ee
source_content_hash: 20844158075f62ae9f8b26bac6485af78355806af127d7a990720ff1f0998d40
generated_at: '2026-12-06T00:40:39+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 20844158075f62ae9f8b
source_anchor: You can now manage Claude Platform resources as code with the Anthropic
  Terraform provider, in beta.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-12-06T00:40:38+00:00'
  source_content_hash: 20844158075f62ae9f8b26bac6485af78355806af127d7a990720ff1f0998d40
  reading_scope: full_text
---

# 使用 Terraform 管理 Claude Platform 资源

博客介绍了当时处于 beta 阶段的官方 Anthropic Terraform provider，可将 Claude Platform 资源作为代码管理，并沿用基础设施的审查、计划和应用流程。覆盖范围包括工作区、服务账号、Workload Identity Federation 签发者与规则，以及 Claude Managed Agents 的代理、环境、保管库和技能；可从 Terraform Registry 安装，源码位于 GitHub。

**阅读价值：**可用于将上述平台资源纳入已有 Terraform 基础设施管理流程，统一审查和执行资源变更。

**证据与限制：**原文仅介绍管理范围与安装入口，未提供部署示例或效果验证；明确说明 beta 期间资源类型和参数可能变化。

[原文](https://claude.com/changelog/manage-claude-platform-with-terraform)

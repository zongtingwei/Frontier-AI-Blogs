---
article_id: f120d71fbae9237ae23f
source_content_hash: ec856e613a0e0ad2d66eadaacd279e7f41a140b30c0bf8f09ad10ea699c47ce1
generated_at: '2026-12-04T12:16:31+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: ec856e613a0e0ad2d66e
source_anchor: Run /claude-api managed-agents-secure in Claude Code to compare a
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:31+00:00'
  source_content_hash: ec856e613a0e0ad2d66eadaacd279e7f41a140b30c0bf8f09ad10ea699c47ce1
  reading_scope: full_text
---

# 一条命令检查 Managed Agents 安全配置

博客介绍，可在 Claude Code 中运行 /claude-api managed-agents-secure，将 Claude Managed Agents 代理的设置与 Anthropic 已发布的安全指南进行对照。代理进入生产环境前，管理员无需逐行人工比对指南与配置，即可用一条命令完成这项检查。

**阅读价值：**适合在上线前快速核对代理配置与官方安全指南，减少人工检查步骤。

**证据与限制：**原文仅说明配置对照能力，未列出检查规则、输出格式或覆盖范围；该检查不等于完成全部安全验证。

[原文](https://claude.com/changelog/managed-agents-security-check-in-claude-code)

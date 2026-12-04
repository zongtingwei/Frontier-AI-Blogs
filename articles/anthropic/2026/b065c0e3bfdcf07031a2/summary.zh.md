---
article_id: b065c0e3bfdcf07031a2
source_content_hash: 72f7b6bb8070a98c39c93e820a465798f95eacac2b3500cb1b51172b60786466
generated_at: '2026-12-04T12:17:01+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 72f7b6bb8070a98c39c9
source_anchor: It blocks anything a rule doesn't allow and logs every decision
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:01+00:00'
  source_content_hash: 72f7b6bb8070a98c39c93e820a465798f95eacac2b3500cb1b51172b60786466
  reading_scope: full_text
---

# Claude Managed Agents 接入 NVIDIA OpenShell 运行时

博客介绍，Claude Managed Agents 构建的代理本已在隔离沙箱中运行，NVIDIA OpenShell 现可作为自托管沙箱的运行时，处于公开测试阶段。OpenShell 以 Apache 2.0 许可证开源，在代理之外限制其可使用的工具、文件、网络连接和数据，阻止规则未允许的操作并记录每项决定，便于限制代理行为及事后审查。

**阅读价值：**需要自托管运行时的团队可用外部规则控制代理的资源访问范围，并通过完整决策日志开展安全审查和审计。

**证据与限制：**该集成处于公开测试阶段，博客未提供性能、兼容性安全效果或独立验证结果；文中另披露 NVIDIA 是 Anthropic 的投资者。

[原文](https://claude.com/changelog/managed-agents-nvidia-openshell)

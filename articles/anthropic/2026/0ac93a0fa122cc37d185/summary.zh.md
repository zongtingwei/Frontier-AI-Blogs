---
article_id: 0ac93a0fa122cc37d185
source_content_hash: ba4b51c5fe87259ddbb7b7811e623a4a846ff0a7682cc85a188da64e518df0b6
generated_at: '2026-12-04T12:17:14+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: ba4b51c5fe87259ddbb7
source_anchor: Memory for Claude Managed Agents is now available in public beta
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:14+00:00'
  source_content_hash: ba4b51c5fe87259ddbb7b7811e623a4a846ff0a7682cc85a188da64e518df0b6
  reading_scope: full_text
---

# Claude Managed Agents 记忆功能公开测试

博客介绍，Claude Managed Agents 的记忆功能当时已进入公开测试，使智能体能把一次会话中学到的内容带入下一次会话，而非每次从零开始。记忆挂载到文件系统，由 Claude 使用现有的 bash 和代码执行工具读写；记忆以文件保存，因此可导出、通过 API 管理，并决定智能体保留哪些内容。

**阅读价值：**帮助当时使用 Managed Agents 的开发者理解跨会话记忆的实现方式，以及如何通过文件和 API 导出、管理和控制智能体保留的内容。

**证据与限制：**原文仅为公开测试功能简介，未提供记忆效果评测、存储限制、隐私安全细节或正式可用时间。

[原文](https://claude.com/changelog/managed-agents-memory-beta)

---
article_id: ae03f4ddcf44e58c3838
source_content_hash: 64002128438a7a2a1eb0d34a2cf0526789bf7df47662d3a1e4e4f31b7f450146
generated_at: '2026-12-04T12:16:37+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 64002128438a7a2a1eb0
source_anchor: Every conversation starts as a chat, and when a task needs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:37+00:00'
  source_content_hash: 64002128438a7a2a1eb0d34a2cf0526789bf7df47662d3a1e4e4f31b7f450146
  reading_scope: full_text
---

# Unified Claude 测试版整合 Chat 与 Cowork

博客介绍，Unified Claude 将 Chat 和 Cowork 合到同一工作入口，成员开始任务前无需再二选一。当时 beta 面向 Team 和 Enterprise 组织的网页、桌面及移动端。每段对话先以聊天开始；任务需要运行代码或处理文件时，Claude 会在 Anthropic 托管的云环境中延续同一会话。功能默认关闭，由 Owner 或 Primary Owner 在 Organization settings > Capabilities 为全组织开启；Enterprise 还可在 Roles 中为自定义角色设置访问权限。

**阅读价值：**组织可在同一对话中衔接普通交流与代码、文件任务，并通过组织级或角色级设置控制测试版访问。

**证据与限制：**使用 HIPAA、客户管理加密密钥（CMEK）或零数据保留（ZDR）的组织当时尚不能使用该 beta；默认关闭且需相应管理权限开启。

[原文](https://claude.com/changelog/unified-claude-enterprise-beta)

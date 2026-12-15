---
article_id: 812728a9b3688d75d604
source_content_hash: 94b0ccef8e00e5b80b62c267dc3428bcd1d84f26c14662b4a1e796fec4dab625
generated_at: '2026-12-15T03:52:10+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 94b0ccef8e00e5b80b62
source_anchor: admins can see the spend for that work by tag
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:52:09+00:00'
  source_content_hash: 94b0ccef8e00e5b80b62c267dc3428bcd1d84f26c14662b4a1e796fec4dab625
  reading_scope: full_text
---

# 聊天与会话成本代码标签测试版

博客介绍，用户当时可给聊天、Claude Code 会话或 Cowork 任务添加 CC-1042 之类成本代码标签，管理员可按标签查看支出；此前只有项目支持标签。用户可在消息框选择“+ > Tags”或输入 /tags 后选值。该 beta 面向符合条件的 Claude Enterprise 组织，默认关闭，Owner 需在组织 Tags 设置中将“Chats and sessions”设为 Optional，结果由管理员在 Spend by tag 页面查看。

**阅读价值：**为将分散聊天、编程会话和任务费用归集到成本代码提供配置路径，并明确启用权限及支出查看入口。

**证据与限制：**仅限当时符合条件的 Enterprise 组织且处于 beta；默认不启用，需要 Owner 主动修改设置，博客未说明标签之外的费用核验方式。

[原文](https://claude.com/changelog/tags-on-chats-and-sessions-beta)

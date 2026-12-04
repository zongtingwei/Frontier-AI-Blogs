---
article_id: edf4ce448cfa624bc6a8
source_content_hash: 9c85e7c34c805145f42895c9f7acddd12a3f7f83b08cada8ee99c3d1c17cfa4a
generated_at: '2026-12-04T12:16:10+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 9c85e7c34c805145f428
source_anchor: Claude Enterprise organizations with ZDR for Claude Code can now use
  artifacts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:10+00:00'
  source_content_hash: 9c85e7c34c805145f42895c9f7acddd12a3f7f83b08cada8ee99c3d1c17cfa4a
  reading_scope: full_text
---

# Claude Code ZDR 组织可使用 Artifacts

博客介绍，已为 Claude Code 启用 Zero Data Retention（ZDR）的 Claude Enterprise 组织，当时可使用此前不可用的 Artifacts。多数 Artifact 类型可用，但 Claude Docs 不可用，且 Claude Code 本身不提供 Artifacts；功能默认关闭，需 Owner 在 Organization settings > Artifacts 中开启。

**阅读价值：**帮助相关企业管理员确认此前受限功能的开放范围、具体例外和启用入口，再决定是否纳入工作流。

**证据与限制：**ZDR 不覆盖 Artifacts，开启前必须核对其是否符合组织数据政策；博客未进一步说明 Artifacts 的数据保留方式。

[原文](https://claude.com/changelog/artifacts-for-claude-code-zero-data-retention)

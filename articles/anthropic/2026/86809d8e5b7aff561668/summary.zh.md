---
article_id: 86809d8e5b7aff561668
source_content_hash: bb87afebf3a2fed2d2aaa6aa41e5807e0fa6fab99cfb0e13ce98ea154aac5c0d
generated_at: '2026-12-04T12:16:01+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: bb87afebf3a2fed2d2aa
source_anchor: Designs and decks can't be shared with other users inside Claude
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:01+00:00'
  source_content_hash: bb87afebf3a2fed2d2aaa6aa41e5807e0fa6fab99cfb0e13ce98ea154aac5c0d
  reading_scope: full_text
---

# Claude Desktop 通过第三方提供商测试 Design 与 Slides

博客介绍，当 Claude Desktop 通过用户配置的提供商运行时，例如 Amazon Bedrock、Google Cloud、Microsoft Foundry 或自建的兼容网关，用户可请求线框图等设计或幻灯片，并直接在 artifact 中编辑。可从 Artifacts 页面或输入 /design、/slides 启动，Claude 也可自行选择类型；5.11492.0 或更高版本还能遵循本机添加或管理员以插件发布的设计系统。

**阅读价值：**适用于在自有或指定模型提供渠道下生成并编辑设计稿、演示文稿，以及按既有设计系统统一输出和选择导出格式。

**证据与限制：**功能默认关闭，管理员须先启用 Artifacts，再启用 Design、Slides 或两者。设计和幻灯片不能在 Claude 内与其他用户共享；设计可导出 HTML、PDF、PNG，幻灯片可导出 PowerPoint、PDF、HTML。

[原文](https://claude.com/changelog/design-and-slides-in-claude-desktop-beta)

---
article_id: 58ff9e1ec341203d389c
source_content_hash: 4335b745649fc3537d75f88d39d3c56a1e980c18c1c3c12ebc16e39f34616bce
generated_at: '2026-12-04T12:17:09+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 4335b745649fc3537d75
source_anchor: The add-on opens Claude in a sidebar next to your
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:09+00:00'
  source_content_hash: 4335b745649fc3537d75f88d39d3c56a1e980c18c1c3c12ebc16e39f34616bce
  reading_scope: full_text
---

# Claude 集成 Google Docs、Sheets 和 Slides

博客介绍，Claude for Google Workspace 当时在所有付费方案公测，插件在文档、表格或演示文稿旁打开侧栏。Claude 可读取当前文件、查看选中内容并直接修改；默认 Ask before edits 模式下，每项修改以审批卡呈现并等待批准。反向的 Docs、Sheets 和 Slides 连接器也在公测，可从 Claude 聊天创建和编辑 Google 文件；管理员可部署插件，Team 和 Enterprise 需 Owner 先启用连接器，Enterprise 的 Compliance API、客户管理加密密钥和 OpenTelemetry 审计导出同样适用于插件。

**阅读价值：**可用于规划带人工审批的 Google 文档编辑流程，以及组织级插件部署、连接器启用和审计配置。

**证据与限制：**插件与连接器当时均为测试版且依赖付费方案；连接器需相应管理员启用，默认编辑仍需逐项批准，不能据此推断支持无监督修改。

[原文](https://claude.com/changelog/claude-for-google-workspace-beta)

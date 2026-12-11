# Compliance API 测试版显示 Microsoft Purview 敏感度标签

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-09

博客介绍，Compliance API 测试版当时可显示成员上传至聊天或项目的 Word、Excel、PowerPoint 和 PDF 文件所带 Microsoft Purview 敏感度标签。标签直接来自上传文件，无需开启功能或在 Purview 中配置；例如标为 Confidential 的表格，其 Activity Feed 上传事件可包含标签 ID，文件元数据和聊天消息端点也能返回聊天文件标签。

### 用途

便于合规团队在现有活动审计和文件元数据流程中关联敏感度标签，识别上传内容的既有分类。

### 证据与限制

功能处于测试版，仅涵盖公告列出的文件类型和 API 场景；API 展示文件已有标签，并不表示会自动分类、修改标签或执行处置策略。

[原文](https://claude.com/changelog/compliance-api-sensitivity-labels-beta)

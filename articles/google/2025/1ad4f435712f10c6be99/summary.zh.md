---
article_id: 1ad4f435712f10c6be99
source_content_hash: 574002548512a24decaaabda61bb57836a16f352f6ae4767802fac9e1ac1b4ab
generated_at: '2026-11-16T11:35:56+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 574002548512a24decaa
source_anchor: Generated charts are tied to the data in the newly created tab
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:56+00:00'
  source_content_hash: 574002548512a24decaaabda61bb57836a16f352f6ae4767802fac9e1ac1b4ab
  reading_scope: full_text
---

# Google Sheets 的 Gemini 支持生成可编辑图表

博客介绍 Gemini 在 Google Sheets 中生成可编辑图表，用户输入包含坐标轴或图表需求的提示，在侧栏预览后插入新标签页，可修改标题、颜色等属性。此前图表仅能作为静态图片插入；此次生成的可编辑图表会随新标签页中的数据变化更新，关联的是该页数据，而非最初分析的原始数据。

**阅读价值：**可用于根据营销表现、现金流或库存数据快速制作图表，再调整样式，并在新标签页维护图表所用数据。

**证据与限制：**某些图表类型仍可能输出图片，无法直接编辑或自动更新。官方建议数据格式一致、标题清晰、无缺失值，并使用具体提示；复杂分析在少于100万个单元格的文件中表现最稳定。使用需开启智能功能和个性化设置并符合订阅条件，原文未提供准确率评测。

[原文](https://workspaceupdates.googleblog.com/2025/06/fully-editable-charts-gemini-in-google-sheets.html)

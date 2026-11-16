---
article_id: 4856868872df0a27ced2
source_content_hash: 22c3c7450578b8904aa309d2d8feed85f127be29744b5425ece1b0a72d77eb5a
generated_at: '2026-11-16T11:38:21+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 22c3c7450578b8904aa3
source_anchor: Charts are not linked to your sheet data, so they won't update automatically
  if your data changes.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:21+00:00'
  source_content_hash: 22c3c7450578b8904aa309d2d8feed85f127be29744b5425ece1b0a72d77eb5a
  reading_scope: full_text
---

# Gemini 在 Google Sheets 中通过 Python 分析数据并生成静态图表

博客介绍 Gemini 在 Google Sheets 中把用户请求转为 Python 代码，执行后分析结果，以识别趋势、模式及变量相关性；部分简单问题仍可能通过公式回答。用户可询问营销渠道表现、基于历史数据预测收入或查找库存异常，并把生成图表作为静态图片插入表格。功能计划自2025年1月29日起推出，预计2月20日完成，覆盖指定 Workspace 版本、教育附加组件、Google One AI Premium 及此前购买的指定 Gemini 附加组件。

**阅读价值：**可作为无需编写代码的数据探索入口，例如先筛选表现最好的产品，再查看销售趋势并生成展示图表。

**证据与限制：**原文建议数据格式一致、表头清晰且无缺失值，并使用具体提示；复杂分析在少于100万个单元格的文件中表现更稳定。图表不随数据更新，插入后不可修改；收入预测仅为应用示例，未报告预测准确率。使用还需开启智能功能和个性化设置。

[原文](https://workspaceupdates.googleblog.com/2025/01/generate-charts-and-insights-with-gemini-google-sheets.html)

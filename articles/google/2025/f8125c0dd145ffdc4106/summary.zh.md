---
article_id: f8125c0dd145ffdc4106
source_content_hash: c3b58bcf8bfcabeb7fb0900446389cfa15735cf658559465fc1e6e6f2c86b4d4
generated_at: '2026-11-16T11:35:48+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c3b58bcf8bfcabeb7fb0
source_anchor: After generating, if an explicitly referenced cell or the prompt is
  updated
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:47+00:00'
  source_content_hash: c3b58bcf8bfcabeb7fb0900446389cfa15735cf658559465fc1e6e6f2c86b4d4
  reading_scope: full_text
---

# Google Sheets 引入 Gemini AI 函数生成、总结和分类文本

博客介绍，Google Sheets 的 AI 函数允许用户在单元格输入提示词和可选数据范围，用 Gemini 生成文本、总结内容、分类或分析情感，也可通过提示词拼接引用不连续单元格。显式引用的单元格或提示词变化后，结果会标记为不同步并保留旧输出，用户可手动刷新；每次仅生成所选 AI 函数单元格中的前200个，完成后可继续选择生成。

**阅读价值：**提供批量生成个性化邮件、概括客户反馈和分类咨询内容的公式示例，并说明结果刷新及分批生成方式。

**证据与限制：**当时仅支持文本输出，原文没有提供准确率或效率对照实验。快速发布自2025年6月25日开始，定期发布自7月22日开始；适用于指定 Business、Enterprise、教育附加组件、Google AI Pro 和 Ultra，以及此前购买 Gemini Business 或 Enterprise 的客户。

[原文](https://workspaceupdates.googleblog.com/2025/06/generate-data-with-gemini-in-google-sheets.html)

---
article_id: 865bd5e780bc476423aa
source_content_hash: d4a99a0d7c6aa1bac9b6eef5f274de2981b11c0c9b957894bc56554dafa17681
generated_at: '2026-11-16T11:31:32+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d4a99a0d7c6aa1bac9b6
source_anchor: We are introducing the ability to loop over a list of items in Google
  Workspace Studio flows
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:31+00:00'
  source_content_hash: d4a99a0d7c6aa1bac9b6eef5f274de2981b11c0c9b957894bc56554dafa17681
  reading_scope: full_text
---

# Workspace Studio 新增列表循环与表格逐行处理

博客介绍 Workspace Studio 流程新增列表循环能力：Ask Gemini 步骤可在 Response format 中选择文本或列表输出，列表可交给 Repeat for each 步骤逐项处理。该循环步骤也能逐行遍历 Google Sheets 数据并执行子步骤，例如根据会议纪要逐项创建任务，或根据销售线索表为每人起草邮件。官方安排从2026年6月2日起推出，预计1至3天可见。

**阅读价值：**可用于把批量输入转为重复执行的流程，减少为每条任务或每位销售线索单独配置步骤的工作。

**证据与限制：**当时适用 Business Starter/Standard/Plus、Enterprise Standard/Plus、Education Fundamentals/Standard/Plus，以及 Google AI Pro for Education、Teaching and Learning 和 AI Expanded Access 附加服务。博客称 AI Expanded Access 用户自2026年9月1日起可获更高用量上限，但未给出具体额度或循环规模限制。

[原文](https://workspaceupdates.googleblog.com/2026/06/introducing-ability-to-loop-over-list-of-items-in-Workspace-Studio.html)

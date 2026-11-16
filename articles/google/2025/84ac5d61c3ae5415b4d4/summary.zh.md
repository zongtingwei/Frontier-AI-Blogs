---
article_id: 84ac5d61c3ae5415b4d4
source_content_hash: 6b11221765508e3c29fd55fcd08a2b34cc76739f62cacdb9f348c9cc38c34433
generated_at: '2026-11-16T11:35:06+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 6b11221765508e3c29fd
source_anchor: Gemini models interpret prompts, evaluate files, and apply appropriate
  data classification labels based on the provided instructions.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:04+00:00'
  source_content_hash: 6b11221765508e3c29fd55fcd08a2b34cc76739f62cacdb9f348c9cc38c34433
  reading_scope: full_text
---

# Google Drive 开放 Gemini 数据分类标签封闭测试申请

博客介绍，Google Drive 当时为 Gemini 数据分类模型开放封闭测试申请，以管理员定义的指令或提示词替代人工标注训练文件与手动模型训练流程。模型据此评估文件并应用分类标签；具备相应标签权限的编辑者和所有者可复核、接受或修改标签。管理员选择标签、提示词及评估范围，审计日志记录自动标注和用户处理行为；测试仅面向 Enterprise Plus，需人工录取且名额有限。

**阅读价值：**可作为设计提示词分类、人工复核与审计流程的参考，评估减少训练数据准备工作是否适合组织现有的数据分类制度。

**证据与限制：**这是产品验证阶段的封闭测试，原文未公布分类准确率、错误类型或规模测试结果。优先参与者为已有分类项目、能主动测试并反馈的组织，最终是否扩大开放在当时仍属计划。

[原文](https://workspaceupdates.googleblog.com/2025/11/gemini-data-classification-google-drive.html)

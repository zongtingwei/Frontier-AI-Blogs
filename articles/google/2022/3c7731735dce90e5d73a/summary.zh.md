---
article_id: 3c7731735dce90e5d73a
source_content_hash: b81e0c705ba686711b491ad4f091396bb41a26ab644170e76f86a1a2fcc79d79
generated_at: '2026-11-16T11:52:35+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b81e0c705ba686711b49
source_anchor: These intelligent, context-aware corrections help you improve and troubleshoot
  many different kinds of formulas
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:52:34+00:00'
  source_content_hash: b81e0c705ba686711b491ad4f091396bb41a26ab644170e76f86a1a2fcc79d79
  reading_scope: full_text
---

# Google Sheets 智能公式纠错

继公式建议之后，Google Sheets 增加了基于上下文的公式纠错，用于发现并改进多类问题，例如 VLOOKUP 错误、范围输入遗漏单元格，以及跨单元格应用公式时未锁定范围。检测到可改进的公式时，建议框会显示替代版本，用户可以接受或拒绝；示例是用 INDEX 与 MATCH 组合反转 VLOOKUP 的列顺序限制。

**阅读价值：**适合检查和调试表格公式，尤其是在查找函数、范围引用和批量填充场景中快速获得可选修正。

**证据与限制：**纠错是建议而非自动替换，用户可关闭；博客未声明建议对所有公式都适用，也未提供准确率或效果评测。功能当时采用延长 rollout，可能超过 15 天才对用户可见。

[原文](https://workspaceupdates.googleblog.com/2022/04/intelligent-corrections-for-formulas-in.html)

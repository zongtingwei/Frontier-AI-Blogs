---
article_id: dd9ff8c74a338d94ec92
source_content_hash: faefb7958a47cf2830a32316b308a22b80b6eeea1423fe6180809808d18fb3e6
generated_at: '2026-11-16T12:47:13+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: faefb7958a47cf2830a3
source_anchor: SmartFill for Google Sheets, which detects and learns patterns between
  columns to intelligently autocomplete data entry
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:47:13+00:00'
  source_content_hash: faefb7958a47cf2830a32316b308a22b80b6eeea1423fe6180809808d18fb3e6
  reading_scope: full_text
---

# Google Sheets 用 SmartFill 自动补全数据

SmartFill 会检测列之间的数据模式，生成相应公式并自动补全其余单元格，例如从全名拆分名字和姓氏。它还可使用 Google Knowledge Graph 的公开数据；Enterprise Plus 用户可使用公司 people Directory 信息补全员工邮箱。

**阅读价值：**适合重复性数据准备和清洗任务，可减少手动录入并快速生成基于模式的列数据。

**证据与限制：**SmartFill 当时默认开启且没有管理员控制；目录集成仅适用于 Enterprise Plus，自动识别结果仍需检查，原文未提供准确率或错误率。

[原文](https://workspaceupdates.googleblog.com/2020/10/smart-fill-google-sheets-automate-data-entry.html)

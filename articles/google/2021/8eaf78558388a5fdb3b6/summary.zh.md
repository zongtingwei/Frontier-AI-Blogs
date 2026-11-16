---
article_id: 8eaf78558388a5fdb3b6
source_content_hash: f8c756d728d433ffd3126d0dda25ddec6a3101085d17a04eeac264e72457013b
generated_at: '2026-11-16T12:46:43+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f8c756d728d433ffd312
source_anchor: When you search for an email address in Gmail, we'll now show all emails
  associated with that specific address and any aliases
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:46:42+00:00'
  source_content_hash: f8c756d728d433ffd3126d0dda25ddec6a3101085d17a04eeac264e72457013b
  reading_scope: full_text
---

# Gmail 搜索结果纳入电子邮件别名

在 Gmail 中搜索电子邮件地址时，结果会包含与该地址及其别名关联的邮件，并覆盖收件人、发件人、抄送、密送字段以及邮件正文中的地址。若只想匹配精确查询，可将查询放在引号中；标签不受影响。

**阅读价值：**用户无需记住同一人的所有别名，也不必分别执行多次搜索，可更完整地查找邮件。

**证据与限制：**该功能没有管理员或终端用户设置；公告说明它也适用于基于含电子邮件查询的多个收件箱分区，但不影响标签搜索。

[原文](https://workspaceupdates.googleblog.com/2021/02/email-aliases-now-included-in.html)

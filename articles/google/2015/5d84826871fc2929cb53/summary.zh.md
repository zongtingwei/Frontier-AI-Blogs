---
article_id: 5d84826871fc2929cb53
source_content_hash: 7916166e32ac0fac5ef7e989a33f4246e6ef4038eb8fe0b5c8e6e2c4823676f2
generated_at: '2026-11-16T12:53:45+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 7916166e32ac0fac5ef7
source_anchor: preventing the renaming of most file type extensions to circumvent
  attachment policies
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:45+00:00'
  source_content_hash: 7916166e32ac0fac5ef7e989a33f4246e6ef4038eb8fe0b5c8e6e2c4823676f2
  reading_scope: full_text
---

# Gmail 合规策略改进：附件内容扫描与文件类型检测

博客介绍两项 Google Apps 邮件合规策略改进。附件扫描：此前内容合规和不当内容设置仅扫描邮件正文和文本附件，现在扩展到扫描常见附件类型（如不同办公套件的文档、演示文稿和电子表格）内的内容。文件类型检测：附件合规设置此前仅依赖文件扩展名识别，现在会扫描识别附件的真实文件类型，防止通过重命名扩展名绕过附件策略。

**阅读价值：**管理员了解邮件安全策略的扫描范围变化，据此设置内容合规、不当内容和附件合规规则，防止扩展名伪装绕过策略。

**证据与限制：**为 2015 年的发布公告，“常见附件类型”未列出完整清单；仅提及管理控制台策略功能，未提供具体检测机制细节。

[原文](https://workspaceupdates.googleblog.com/2015/07/better-email-security-and-compliance.html)

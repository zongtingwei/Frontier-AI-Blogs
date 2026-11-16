---
article_id: 6eb6d8e457dc2ebd8a28
source_content_hash: 448704cf35641926506ae40dfc35b7a51505b06beb98647959d4c2941366fca5
generated_at: '2026-11-16T12:53:17+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 448704cf35641926506a
source_anchor: We now correlate spam signals with attachment and sender heuristics
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:17+00:00'
  source_content_hash: 448704cf35641926506ae40dfc35b7a51505b06beb98647959d4c2941366fca5
  reading_scope: full_text
---

# Gmail 增强恶意附件防护

博客介绍 Gmail 将垃圾邮件信号与附件和发件人启发式特征结合，用于预测包含新型或未见过恶意软件的邮件，从而加强对零日威胁、勒索软件和多态恶意软件的防护。Gmail 还阻止高风险的可执行文件和 JavaScript 文件，并称机器学习使垃圾邮件检测准确率超过 99%，新防护每天额外拒收数亿封邮件。

**阅读价值：**适合管理员了解 Gmail 附件过滤机制，并结合现有病毒拒收、阻止发送受感染附件和阻止下载等措施进行安全管理。

**证据与限制：**超过 99% 的准确率和每天数亿封邮件是官方自报指标，不等于所有威胁均被识别；文章未提供独立评测、误报率或具体样本。

[原文](https://workspaceupdates.googleblog.com/2017/05/new-built-in-gmail-protections-to.html)

---
article_id: 11ddabd4d4a03cc4ad52
source_content_hash: 50f94e8a457d897bb71b9d6979ebd69fbf608c1288c1dfd429fdc0ed0f189371
generated_at: '2026-11-16T11:38:14+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 50f94e8a457d897bb71b
source_anchor: With DLP capabilities in Gmail, organizations can identify, monitor,
  and control the sharing of sensitive data.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:14+00:00'
  source_content_hash: 50f94e8a457d897bb71b9d6979ebd69fbf608c1288c1dfd429fdc0ed0f189371
  reading_scope: full_text
---

# Gmail 数据丢失防护正式发布

博客宣布 Gmail 数据丢失防护（DLP）正式发布，通过规则识别、监控和控制敏感数据外发，检测范围包括正文、附件、邮件标头和主题。管理员可按域、组织单位或群组配置规则，也可将已有 Drive 和 Chat 规则扩展至 Gmail，并查看相关事件。官方建议新规则先以“仅审核”模式验证，再按需启用阻止发送或警告。

**阅读价值：**为管理员规划邮件敏感信息管控提供具体配置路径，并给出先审核验证、再执行拦截的部署步骤。

**证据与限制：**原文未报告检测准确率或实际泄露降低幅度；扫描可同步或异步。当时适用于 Enterprise Standard/Plus、列明的 Education 版本及 Teaching & Learning 附加组件、Frontline Standard 和 Cloud Identity Premium。

[原文](https://workspaceupdates.googleblog.com/2025/02/gmail-data-loss-prevention-general-availability.html)

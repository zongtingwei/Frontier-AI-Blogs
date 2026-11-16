---
article_id: 20d3cc0e70fed144d000
source_content_hash: 58e6eeb7f211a880fc0ed802446a2ebee2dbfbcf0df5c5e9505bb9777c08eaac
generated_at: '2026-11-16T12:39:25+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 58e6eeb7f211a880fc0e
source_anchor: We’re adding 40+ content detectors, which expand the type of content
  that data loss prevention
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:39:25+00:00'
  source_content_hash: 58e6eeb7f211a880fc0ed802446a2ebee2dbfbcf0df5c5e9505bb9777c08eaac
  reading_scope: full_text
---

# Google Drive DLP 增加内容检测器和区域安全检测器

Google Drive 数据丢失防护新增 40 多种内容检测器，可识别 SEC 文件、法律文书、税务文件、合同、专利、简历、财务表单、源代码和系统日志等内容。系统还增加 40 多个区域安全参数，包括身份令牌、API 密钥、比利时身份证件、全球 VIN、德国税号和印度 GST；这些机器学习检测器预先训练，无需管理员额外训练。

**阅读价值：**管理员可据此制定外部共享限制、分类标签、上传阻止或警告规则，降低敏感内容意外暴露风险。

**证据与限制：**博客只说明检测器用于内容识别和策略执行，没有提供检测准确率、误报率或实际泄露减少量。功能适用于列出的 Enterprise、Education 和 Cloud Identity Premium 版本，不适用于多个 Essentials、Business、Frontline、Nonprofits、旧版 G Suite 和 Cloud Identity Free 版本。

[原文](https://workspaceupdates.googleblog.com/2022/02/new-intelligent-content-based-detection.html)

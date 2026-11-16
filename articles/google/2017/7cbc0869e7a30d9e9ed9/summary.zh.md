---
article_id: 7cbc0869e7a30d9e9ed9
source_content_hash: 229453339e28c8888850a9db68b749e2044711412c1b766b576e3bc24c49050f
generated_at: '2026-11-16T12:43:46+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 229453339e28c8888850
source_anchor: allowing you to upload, from within the Admin Console, additional root
  certificates that you want Hosted S/MIME to trust
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:46+00:00'
  source_content_hash: 229453339e28c8888850a9db68b749e2044711412c1b766b576e3bc24c49050f
  reading_scope: full_text
---

# Gmail 托管 S/MIME 支持上传自定义根证书

博客介绍 Gmail 托管 S/MIME 新增管理控制台功能，管理员可上传额外根证书供 Hosted S/MIME 信任。此前证书须来自符合严格指南的受信根 CA，不满足要求的收件人会显示“不受信任”而无法发送加密邮件。上传额外根证书可移除该“不受信任”提示，但官方建议同时评估现行证书最佳实践。

**阅读价值：**企业邮件管理员可了解如何在管理控制台上传受信根证书，扩展可发送 S/MIME 加密邮件的收件人范围。

**证据与限制：**仅限当时的 G Suite Enterprise 客户；接受额外根证书只移除“不受信任”指示，不一定等同于符合安全最佳实践；功能可见性有1至3天全量发布周期。

[原文](https://workspaceupdates.googleblog.com/2017/09/hosted-smime-now-supports-root-certificate-authorities.html)

# Gmail 托管 S/MIME 支持上传自定义根证书

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-09-22

博客介绍 Gmail 托管 S/MIME 新增管理控制台功能，管理员可上传额外根证书供 Hosted S/MIME 信任。此前证书须来自符合严格指南的受信根 CA，不满足要求的收件人会显示“不受信任”而无法发送加密邮件。上传额外根证书可移除该“不受信任”提示，但官方建议同时评估现行证书最佳实践。

### 用途

企业邮件管理员可了解如何在管理控制台上传受信根证书，扩展可发送 S/MIME 加密邮件的收件人范围。

### 证据与限制

仅限当时的 G Suite Enterprise 客户；接受额外根证书只移除“不受信任”指示，不一定等同于符合安全最佳实践；功能可见性有1至3天全量发布周期。

[原文](https://workspaceupdates.googleblog.com/2017/09/hosted-smime-now-supports-root-certificate-authorities.html)

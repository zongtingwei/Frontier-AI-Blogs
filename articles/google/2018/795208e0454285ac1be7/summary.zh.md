---
article_id: 795208e0454285ac1be7
source_content_hash: 06b2182010e8d536573c97599487592b14ad1c2b8d730f462d42ea4b0615e1d9
generated_at: '2026-11-16T12:53:15+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 06b2182010e8d536573c
source_anchor: we only scanned the message's MIME header for the attachment's filename
  extension
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:14+00:00'
  source_content_hash: 06b2182010e8d536573c97599487592b14ad1c2b8d730f462d42ea4b0615e1d9
  reading_scope: full_text
---

# Gmail 附件合规功能改进：按文件内容识别文件类型

博客介绍 G Suite 管理员可使用 Gmail 数据防泄漏（DLP）扫描用户收发邮件。此次针对附件合规（attachment compliance）功能改进：此前搜索自定义文件类型时只扫描 MIME 头中的扩展名，改名扩展名可能漏检；勾选“Also match files based on file format”后还会扫描附件内容以判断文件类型。仅适用于自定义文件类型搜索，Office 文档、视频、图片等类型此前已按内容扫描。

**阅读价值：**帮助管理员配置更严格的附件合规规则，识别被改扩展名的附件，降低数据外泄风险；规则设置可参考 Help Center 文档。

**证据与限制：**仅覆盖若干受支持的文件类型；功能为 G Suite 全版本发布，2018 年 1 月推出，仅影响管理员操作，当时的服务能力不代表现状。

[原文](https://workspaceupdates.googleblog.com/2018/01/improved-attachment-compliance-in-gmail.html)

---
article_id: 89a2d5453c0615b1a7b1
source_content_hash: 34d5cec0c81d159f5cba4e9eef26cca26f51488758434035b5464813be43dae8
generated_at: '2026-11-16T12:42:39+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 34d5cec0c81d159f5cba
source_anchor: Tag endpoint devices running Chrome as approved or blocked
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:38+00:00'
  source_content_hash: 34d5cec0c81d159f5cba4e9eef26cca26f51488758434035b5464813be43dae8
  reading_scope: full_text
---

# Endpoint verification 支持对 Chrome、Mac 和 Windows 设备的公司数据访问控制

博客介绍管理员可为安装 endpoint verification 的桌面设备（Chromebook 及运行 Chrome 浏览器的设备）标记为“批准”或“阻止”，并在 Access Context Manager 中据此配置访问级别，把原先移动设备管理才有的细粒度控制扩展到桌面设备。可设置新注册设备是否需管理员人工审批，批准/阻止操作会在管理控制台生成审计事件。

**阅读价值：**管理员可据此限制丢失或被入侵设备对 G Suite 应用的访问，查看设备清单并按内部标准审批新设备，并可配置审批请求的邮件通知。

**证据与限制：**手动设备审批默认关闭，需在域或 OU 级别启用；单独设备访问控制默认开启；2019 年 2 月 28 日全面推出，适用所有 G Suite 版本。

[原文](https://workspaceupdates.googleblog.com/2019/02/endpoint-verification-corporate-data.html)

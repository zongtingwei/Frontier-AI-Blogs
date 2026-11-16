---
article_id: a5ace5c758ecd829e415
source_content_hash: b3fcfa498bd91eda462fbce970d5752b42cfa5a4997727b06d752b410a86f401
generated_at: '2026-11-16T12:44:24+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: b3fcfa498bd91eda462f
source_anchor: audits activities on iOS and Android devices managed by Google Mobile
  Management
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:22+00:00'
  source_content_hash: b3fcfa498bd91eda462fbce970d5752b42cfa5a4997727b06d752b410a86f401
  reading_scope: full_text
---

# Google Apps 推出 Mobile Audit：在管理控制台监控受管设备关键活动

博客介绍 Google Apps 推出 Mobile Audit 功能，可审计由 Google Mobile Management 管理的 iOS 和 Android 设备上的活动，包括移动应用变更、操作系统更新和设备设置更改。管理员可在 Admin console 的 Reports 页面查看审计事件，并按事件名称、设备 ID、用户名或日期时间过滤，还可设置提醒（alerts）在特定活动发生时收到通知。博客举例说明设备丢失时管理员可通过审计记录判断是否直接擦除还是封锁设备。

**阅读价值：**帮助管理员通过设备审计记录排查可疑活动（如登录失败尝试或序列号变更），据此选择封锁或擦除等更合适的处理措施，并配置自动提醒。

**证据与限制：**仅持 Google Apps Unlimited 许可证的用户（不含 Google Apps for Education）的移动事件会被审计；内容为2016年官方发布信息，采用数周渐进式上线。

[原文](https://workspaceupdates.googleblog.com/2016/05/monitor-key-activities-on-managed.html)

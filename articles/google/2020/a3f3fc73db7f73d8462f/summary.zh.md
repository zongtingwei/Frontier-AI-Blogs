---
article_id: a3f3fc73db7f73d8462f
source_content_hash: c2f98762f8cc22424293234531ca269c0fb8fdd5eb37392899c9a76ee2378304
generated_at: '2026-11-16T12:42:03+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c2f98762f8cc22424293
source_anchor: The new system is separate from the legacy Drive DLP system
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:02+00:00'
  source_content_hash: c2f98762f8cc22424293234531ca269c0fb8fdd5eb37392899c9a76ee2378304
  reading_scope: full_text
---

# Google Drive 推出新版数据防泄漏（DLP）系统

博客介绍面向 Google Drive 的新版数据防泄漏系统，位于管理控制台的 Security > Data Protection，与旧版系统并存且相互独立。新系统提供嵌套条件、基于数量的检测、更细的检测阈值、针对注释/正文等内容的定向检测、DLP 事件管理仪表板、Dry Run 测试、90多个预定义内容检测器及基于角色的管理员权限等。

**阅读价值：**管理员可了解如何配置更精细的 DLP 策略、用 Dry Run 在不阻断的情况下监控环境、手动重建规则以从旧版迁移，并按需对组或 OU 设置策略范围。

**证据与限制：**功能默认关闭，需在域、OU 或组级别启用；仅面向 G Suite Enterprise、G Suite for Education、G Suite Enterprise for Education 和 Drive Enterprise 客户，不适用于 G Suite Basic、Business 和 Nonprofits 版本；新旧规则不互通，迁移需手动重建。

[原文](https://workspaceupdates.googleblog.com/2020/01/new-DLP-system-for-Google-drive.html)

---
article_id: 1bf0dd177475e74ef185
source_content_hash: 575376a042205a6a171f644b6775afe25aa34cc17d9cd67a17b80eca0eec45f9
generated_at: '2026-11-16T12:52:55+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 575376a042205a6a171f
source_anchor: Was a file or folder shared externally at a previous point in time?
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:52:55+00:00'
  source_content_hash: 575376a042205a6a171f644b6775afe25aa34cc17d9cd67a17b80eca0eec45f9
  reading_scope: full_text
---

# Google Drive 审计日志新增文件可见性筛选器

博客宣布 G Suite 管理控制台的 Drive 审计日志新增四类筛选器：先前可见性、当前可见性、可见性变更和项目类型，其中项目类型包括 JPEG、PDF、PNG、MP4、Microsoft Word 等新类别。管理员可据此追踪文件曾否被外部共享或公开访问，并快速定位权限变更。

**阅读价值：**帮助管理员审查域内 Drive 文件的共享与权限变化，识别文件由内部可见变为外部可见等情形，并按常见文件类型做更细粒度分析。

**证据与限制：**仅面向管理员，且仅限 G Suite Business、Education 和 Enterprise 版；描述为2017年功能发布时状态。

[原文](https://workspaceupdates.googleblog.com/2017/07/an-easier-way-to-view-changes-to.html)

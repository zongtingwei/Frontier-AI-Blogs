---
article_id: 934d6f7e9d5132c15a8b
source_content_hash: 843d520c730befdc38156f2a15ee5225b773378a2d7482011c8e3cd1b4f0c187
generated_at: '2026-11-16T12:42:36+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 843d520c730befdc3815
source_anchor: 'we’re making the following changes: - Additional improvements to the
  [Groups Settings API]'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:35+00:00'
  source_content_hash: 843d520c730befdc38156f2a15ee5225b773378a2d7482011c8e3cd1b4f0c187
  reading_scope: full_text
---

# Google Groups 设置变更计划更新及配套资源

博客介绍 2019 年 3 月对 Google Groups 设置变更计划的更新：根据反馈，“Post as the group”不再合并、“New member posts are moderated”不再弃用，“Take topics”将并入内容元数据设置。Groups Settings API 于 2019 年 3 月 25 日更新，暴露待合并设置、custom roles、collaborative inbox 和群组可见性等位；另提供 Google Sheet 供管理员预测群组的新设置。

**阅读价值：**管理员可用 API 审计现有群组设置并用 Google Sheet 核对合并后的推断值，为 5 月 6 日（Rapid）和 6 月 3 日（Scheduled）的发布做准备；开发者可据此调整 API 调用。

**证据与限制：**内容为 2019 年官方发布说明，反映当时计划，后续设置可能再变化；合并设置的推断值仅在发布前为只读。

[原文](https://workspaceupdates.googleblog.com/2019/03/an-updated-plan-resources-for-upcoming.html)

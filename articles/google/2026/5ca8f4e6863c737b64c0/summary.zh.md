---
article_id: 5ca8f4e6863c737b64c0
source_content_hash: ffe034ee817f64cd2803cb23b73d30716981315ab40989c3555d7a13a11f9706
generated_at: '2026-11-16T11:09:01+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ffe034ee817f64cd2803
source_anchor: enable external sharing for Gemini Notebook using granular controls
  in the Admin console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:01+00:00'
  source_content_hash: ffe034ee817f64cd2803cb23b73d30716981315ab40989c3555d7a13a11f9706
  reading_scope: full_text
---

# Admin 控制台新增 Gemini Notebook 外部共享管理

博客宣布管理员可在 Admin 控制台中对 Gemini Notebook 启用外部共享的细粒度控制，此前仅有一个整体开关。新增四种共享选项：Off（默认，禁止域外共享）、Trusted Domains（仅限受信任域名白名单内共享）、On（可共享至任意外部邮箱）、On with public notebook sharing（可创建任何持链接者可访问的公共笔记本）。设置可在域、OU 或群组级别配置。

**阅读价值：**管理员可按组织合规需求在不同层级设置外部共享策略，例如默认关闭、或通过可信域白名单限制共享范围。

**证据与限制：**该功能默认 OFF，需管理员主动开启；为博客当时的产品公告，面向所有 Google Workspace 客户，2026 年 9 月 10 日起逐步推出。

[原文](https://workspaceupdates.googleblog.com/2026/09/manage-external-sharing-for-gemini-notebook-in-the-Admin-console.html)

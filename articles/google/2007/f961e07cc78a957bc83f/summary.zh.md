---
article_id: f961e07cc78a957bc83f
source_content_hash: 1ac6f6d6938c1cdd77e3501e99313e35dd50a1e510b16668fd527f73c0c92bea
generated_at: '2026-11-16T12:47:07+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 1ac6f6d6938c1cdd77e3
source_anchor: inbound and outbound filtering on content like social security numbers,
  phone numbers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:06+00:00'
  source_content_hash: 1ac6f6d6938c1cdd77e3501e99313e35dd50a1e510b16668fd527f73c0c92bea
  reading_scope: full_text
---

# Premier Edition 的 Postini 邮件策略管理控制改进

博客介绍 Google Apps Premier Edition 管理员当时可通过 Postini 管理界面使用正则表达式设置邮件策略规则，实现对社保号、电话号码等结构化信息的入站和出站内容过滤。访问方式为登录 Premier Edition 管理控制面板并启动 Postini 管理界面进行配置。

**阅读价值：**了解当时如何用正则表达式配置基于内容的邮件过滤规则，用于敏感信息外发防护。

**证据与限制：**当时仅覆盖 Premier Edition，且仅限 US English；为 2007 年官方产品更新说明，管理界面和配置方式不代表现状。

[原文](https://workspaceupdates.googleblog.com/2007/11/postini-policy-management-controls.html)

---
article_id: 41db91a98748623c6006
source_content_hash: 848c1ec7f6192fcf5c19df59bff80bf8f7b9b8a559f6e8da07d0d114bdc55d42
generated_at: '2026-11-16T11:43:25+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 848c1ec7f6192fcf5c19
source_anchor: When disabled, end users cannot create, edit or respond to Google Forms
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:25+00:00'
  source_content_hash: 848c1ec7f6192fcf5c19df59bff80bf8f7b9b8a559f6e8da07d0d114bdc55d42
  reading_scope: full_text
---

# Google Forms新增更细粒度的管理员控制

博客介绍Admin console中的新开关，可控制哪些用户访问Google Forms功能和服务。管理员可在域、组织单位或群组级别关闭Forms；关闭后，终端用户不能创建、编辑或回答表单，但该设置依赖Drive and Docs服务保持开启。

**阅读价值：**组织可按部门、群组或域限制Forms使用，配合数据治理和业务流程控制表单创建、编辑及响应权限。

**证据与限制：**Forms默认开启；若整个Drive and Docs服务关闭，该专用设置不会生效。文章记录的是2023年8月的逐步发布。

[原文](https://workspaceupdates.googleblog.com/2023/08/more-granular-control-for-google-forms.html)

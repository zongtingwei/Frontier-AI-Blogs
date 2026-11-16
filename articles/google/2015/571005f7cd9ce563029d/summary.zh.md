---
article_id: 571005f7cd9ce563029d
source_content_hash: b6e1f44510bbee689c96cc86b94f03469c12cc697381956b1cad8407e5ed9b51
generated_at: '2026-11-16T12:45:10+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: b6e1f44510bbee689c96
source_anchor: allow Drive content to be viewed by recipients outside of their domain,
  without them having to sign-in
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:08+00:00'
  source_content_hash: b6e1f44510bbee689c96cc86b94f03469c12cc697381956b1cad8407e5ed9b51
  reading_scope: full_text
---

# Google Drive 链接支持域外免登录查看

博客介绍当时为 Google Apps 管理员新增的选项：允许域外接收者无需登录 Google 账户即可查看 Drive 内容，适用于向外部机构（如设计公司、餐饮供应商）分享营销材料或清单。该功能默认关闭，需在管理控制台 Apps > Google Apps > Drive > Sharing settings 中启用。

**阅读价值：**帮助管理员评估是否允许与未使用 Google 账户的外部协作者共享 Drive 内容，并了解启用路径。

**证据与限制：**功能默认关闭，需管理员主动启用；为 2015 年功能说明，开启会降低访问控制强度，需自行权衡。

[原文](https://workspaceupdates.googleblog.com/2015/03/share-drive-links-for-viewing-outside.html)

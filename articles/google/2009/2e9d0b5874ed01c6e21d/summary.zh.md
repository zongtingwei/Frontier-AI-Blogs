---
article_id: 2e9d0b5874ed01c6e21d
source_content_hash: 78bdad410fc2ca023e48aaf732bcdd9b7db266c2ee10f5e14ef1a9d31ce5695e
generated_at: '2026-11-16T12:46:27+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 78bdad410fc2ca023e48
source_anchor: These limits stop any synchronization that deletes more than the specified
  percentage (or number)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:26+00:00'
  source_content_hash: 78bdad410fc2ca023e48aaf732bcdd9b7db266c2ee10f5e14ef1a9d31ce5695e
  reading_scope: full_text
---

# Google Apps Directory Sync 发布 1.6.12 新版本

博客介绍 Google Apps Directory Sync 1.6.12 版本，新功能包括与用户自管 Groups 服务兼容，可自动检测用户创建的群组且不会删除或覆盖它们；删除限制现适用于用户、群组和共享联系人，同步过程中删除超过指定百分比或数量时会被阻止。该版本适用于 Premier 和 Education 版本。

**阅读价值：**管理员可评估是否升级到 1.6.12，利用删除限制防止误删大量用户、群组或共享联系人，并从下载页面获取安装包和版本说明。

**证据与限制：**内容为 2009 年公告，仅描述当时版本功能；博客未给出删除限制的默认值或具体配置方法细节。

[原文](https://workspaceupdates.googleblog.com/2009/12/new-version-of-google-apps-directory.html)

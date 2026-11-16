---
article_id: 7adb1fa328194b1d909b
source_content_hash: 480036ac7bd65bce01bd39dff9c0619f8a046022627ffa6c2080d47df75a48bc
generated_at: '2026-11-16T12:53:50+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 480036ac7bd65bce01bd
source_anchor: control who can remove content from your domain's Team Drives
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:50+00:00'
  source_content_hash: 480036ac7bd65bce01bd39dff9c0619f8a046022627ffa6c2080d47df75a48bc
  reading_scope: full_text
---

# 新增控制谁可将域内容移出 Team Drives 的设置

博客介绍管理控制台新增的共享设置，允许 G Suite 管理员控制谁能将内容从本域 Team Drives 移出，涵盖从本域 Team Drive 移至外部域的 Team Drive 或 My Drive，以及从本域用户 My Drive 移至外部域 Team Drive 两种情形。设置提供“Anyone”“No one”“Only users in this domain”三个选项，默认为“Anyone”，按组织单位（OU）级别以文件所有者的 OU 生效；若域关闭外部共享则该设置不可用。

**阅读价值：**管理员可利用该设置防止数据经 Team Drives 移出组织，按 OU 细化外移权限；设置位置为 Apps > G Suite > Settings for Drive and Docs > Sharing settings。

**证据与限制：**该设置不阻止通过添加协作者或共享对话框转移所有权，仅控制移动共享 Team Drive 内容导致的转移；适用于 Team Drives 所在的 Enterprise、Business、Education 版本，为 2017 年功能。

[原文](https://workspaceupdates.googleblog.com/2017/11/control-who-can-move-your-domains.html)

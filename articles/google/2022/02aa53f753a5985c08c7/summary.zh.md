---
article_id: 02aa53f753a5985c08c7
source_content_hash: 4199bd14e1ff6aa63b6f82e26bc5ada8693bea49270fc515897d6ce33cc5b9b8
generated_at: '2026-11-16T11:46:43+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4199bd14e1ff6aa63b6f
source_anchor: Admins can now turn the following actions on or off for Google Workspace
  data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:43+00:00'
  source_content_hash: 4199bd14e1ff6aa63b6f82e26bc5ada8693bea49270fc515897d6ce33cc5b9b8
  reading_scope: full_text
---

# iOS设备新增Workspace数据外泄控制

Google Workspace扩展了iOS数据外泄防护，管理员可分别控制Workspace数据复制到个人应用、通过AirDrop或iOS共享表单发送到个人账号、AirPrint打印、保存到文件、保存图片或视频到iOS照片，以及分配给通讯录等操作。设置可应用到组织单位级别，并在Admin console的iOS数据共享设置中配置。

**阅读价值：**适合企业按组织单位限制敏感数据从受管Workspace应用流向个人应用、设备存储或外部账号。

**证据与限制：**博客只说明管理员策略和受限行为，不提供实际阻断效果或安全事件数据；终端用户没有独立设置，受限操作通常不显示，只有“Save to files”会弹出提示。适用范围限于指定Enterprise和Cloud Identity Premium客户。

[原文](https://workspaceupdates.googleblog.com/2022/12/more-workspace-data-protection-ios-devices.html)

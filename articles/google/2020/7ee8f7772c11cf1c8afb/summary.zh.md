---
article_id: 7ee8f7772c11cf1c8afb
source_content_hash: 69f424846613cec4ec292e909e1bbcefae342372ab1cf0f40f3644a6738fea63
generated_at: '2026-11-16T12:42:24+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 69f424846613cec4ec29
source_anchor: This backup feature is limited to WhatsApp at launch, but other apps
  could be added
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:23+00:00'
  source_content_hash: 69f424846613cec4ec292e909e1bbcefae342372ab1cf0f40f3644a6738fea63
  reading_scope: full_text
---

# Google Drive 新增第三方应用备份的管理员控制

博客介绍管理员现可在管理控制台控制 Android 用户能否将第三方应用（发布时仅 WhatsApp）数据备份到 G Suite 账户，此前所有启用 Drive 的用户均可备份且无专门控制项。备份完成后不计入 G Suite 存储配额；WhatsApp 备份仅限 Android，一年未更新的备份自动删除。该功能属附加服务，不受 G Suite 服务条款覆盖。

**阅读价值：**管理员可了解设置位置（Admin console > Apps > Additional Google Services > Third-Party App Backups）、可按域/OU/组控制，以及备份存储和过期规则；用户可在 Drive 的 Storage 区查看和删除备份。

**证据与限制：**发布时仅支持 WhatsApp；用户在 Drive 中无法查看备份内容，只能用于恢复；管理员关闭功能后用户设备可能收到备份异常通知；原帖关于存储配额和上线时间的表述曾在2020年2月19日更正。

[原文](https://workspaceupdates.googleblog.com/2020/02/third-party-app-backups-google-drive.html)

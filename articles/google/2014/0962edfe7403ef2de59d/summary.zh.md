---
article_id: 0962edfe7403ef2de59d
source_content_hash: b69a9fbff6326652c1dab4759e2dc2f3eccd26d754db9518c1f44d4c17e89ab2
generated_at: '2026-11-16T12:45:05+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: b69a9fbff6326652c1da
source_anchor: integrates Google mobile apps with native iOS device management
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:05+00:00'
  source_content_hash: b69a9fbff6326652c1dab4759e2dc2f3eccd26d754db9518c1f44d4c17e89ab2
  reading_scope: full_text
---

# Google Apps iOS Sync 新增安全策略与报表

博客介绍针对iOS Sync移动设备管理（MDM）方案的更新：新增备份策略（要求加密备份、是否允许iCloud备份文档、键值与钥匙串）和锁屏策略（是否允许锁屏显示控制中心、通知和"today"视图）；管理控制台新增7天/30天活跃的受管设备、用户及Android/iOS设备报表，加入OS版本与Sync类型的折线图趋势、iOS Sync同步类型和iOS 8等新版支持，设备信息刷新后含IMEI、OS版本、机型和序列号。

**阅读价值：**管理员可按新策略控制iOS设备备份与锁屏行为，并用更新后的报表跟踪设备趋势与明细。

**证据与限制：**为当时发布说明，报表默认仅三项可选，需在Select reports > Mobile中添加更多；功能以实际控制台为准。

[原文](https://workspaceupdates.googleblog.com/2014/12/new-reports-policies-and-more-for-ios.html)

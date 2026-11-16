---
article_id: b73f181113c18b6fdf0f
source_content_hash: 77b9d812c6325d0eaa27ae1b88bf1418c5badc3f56c98a417969fd675464e764
generated_at: '2026-11-16T11:45:04+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 77b9d812c6325d0eaa27
source_anchor: you can now make bulk updates to your device settings by uploading
  a modified export
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:45:04+00:00'
  source_content_hash: 77b9d812c6325d0eaa27ae1b88bf1418c5badc3f56c98a417969fd675464e764
  reading_scope: full_text
---

# Google Meet硬件设备舰队管理更新

管理员现在可按设备列表中的活动筛选条件导出舰队数据，并上传修改后的CSV批量更新设备设置；还可暂时静默设备和外设告警、设置持续时间和备注，并按静默状态筛选。批量更新没有自动回滚方式，管理员应保留干净的旧导出文件，且需具备相应Meet硬件管理权限。

**阅读价值：**适合大规模Meet硬件舰队的集中配置、维护期间告警抑制和设备状态管理，可减少逐台操作。

**证据与限制：**批量更新可能影响数百或数千台设备，原文明确没有自动撤销机制，只能再次上传旧导出文件恢复；该功能暂不支持分配日历，权限要求因操作而异。

[原文](https://workspaceupdates.googleblog.com/2023/10/updates-for-exporting-and-bulk-configuring-google-meet-hardware-devices.html)

---
article_id: 836035613dc73c973902
source_content_hash: 8ffc319c1785623dd963c5b9d2eea668367be613a5238ed7f86de95520692569
generated_at: '2026-11-16T11:09:59+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8ffc319c1785623dd963
source_anchor: This feature does not collect or store any personally identifiable
  information (PII). Because occupancy detection processes data locally
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:59+00:00'
  source_content_hash: 8ffc319c1785623dd963c5b9d2eea668367be613a5238ed7f86de95520692569
  reading_scope: full_text
---

# Google Meet 在 Neat 会议室硬件上推出占用人数统计

博客介绍 Google Meet 的占用计数功能现已扩展到基于 Android 的 Neat 会议室硬件，与此前 ChromeOS 设备上的能力一致。该功能统计会议室使用情况，帮助组织根据数据优化办公空间与房间配置，例如识别因设备老旧而被回避的房间。管理员可在 Google Admin 控制台查看占用数据并下载为表格，功能默认关闭，可在域名、OU 或群组级别启用。

**阅读价值：**可了解功能的隐私与部署细节：占用检测在设备本地处理数据，不收集或存储个人可识别信息（PII）；因本地处理，摄像头 LED 指示灯在计数期间可能保持熄灭；适用于所有使用 Neat AOSP 硬件设备的 Google Workspace 客户，2026 年 7 月 6 日起扩展推出。

**证据与限制：**博客未提供检测精度数据或不同硬件型号的表现差异；LED 行为与设备相关，需查阅厂商文档；为官方功能说明，非独立评测。

[原文](https://workspaceupdates.googleblog.com/2026/07/occupancy-counting-now-available-for-Google-Meet-on-Neat-room-hardware.html)

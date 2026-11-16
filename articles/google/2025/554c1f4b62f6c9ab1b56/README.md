# Google Meet 硬件管理日志增加更细粒度信息

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-07-01

博客介绍 Google Meet 硬件 Admin log events 的粒度改进，并将 “HANGOUTS DEVICE SETTING” 事件类别替换为 “GOOGLE MEET HARDWARE”。设备生命周期、组织单位归属、属性修改、批量操作和设备命令等操作会记录在新事件下，日志还可包含设备 ID、序列号资源 ID、设备类型、操作和设置名称等信息。

### 用途

管理员可用更完整的审计记录追踪 Meet 硬件变更、排查问题并更新日志筛选、脚本或规则。新事件筛选器界面自 2025 年 7 月 7 日可见，管理员可利用过渡期调整脚本或规则。

### 证据与限制

“Chromebox for meetings Device Setting Change” 将在后续发布中移至 “APPLICATION SETTING”。新筛选器出现后，数据仍暂存于旧的 “Hangouts Device Settings” 事件下，并自 2025 年 7 月 21 日开始进入新事件；部分字段默认不显示，需要通过 Manage columns 添加。

[原文](https://workspaceupdates.googleblog.com/2025/07/google-meet-hardware-admin-log-event-improvements.html)

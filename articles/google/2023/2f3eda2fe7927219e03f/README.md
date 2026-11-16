# Google Meet 硬件管理新增外围设备问题监控

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-06-21

Google Meet 硬件 Admin console 新增缺少显示器、控制器、默认摄像头、默认麦克风、默认扬声器和白板摄像头等问题的检测与监控。这些问题会显示在设备列表的外围设备状态和问题时间线中，并支持电子邮件与短信提醒；管理员还可直接清除设备详情页中已设定的默认外围设备。

### 用途

管理员可用这些状态和提醒更快发现会议室关键设备缺失，集中排查房间健康状况，并在需要时清除错误的默认设备设置。

### 证据与限制

显示器问题通常仅在设备实际断开时触发，但不同厂商对 CEC 的实现可能导致行为差异，需自行测试。控制器问题只在没有符合条件的触控控制器或遥控器时触发；功能当时分阶段推送，问题数据或提醒可能短暂延迟。

[原文](https://workspaceupdates.googleblog.com/2023/06/monitor-more-google-meet-hardware-issues.html)

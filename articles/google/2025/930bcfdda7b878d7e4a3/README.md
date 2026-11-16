# Google Meet 通过静默测试验证大规模 eCDN 配置

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-16

博客介绍 Silent Test 模式：观众播放来自 Google 服务器的媒体，客户端同时建立对等网络、交换真实媒体并产生网络负载，以模拟 eCDN 分发。管理员可用真实用户和设备验证对等策略及网络配置，在 Meet Quality Tool 查看标记为静默测试的统计与连接问题；官方所称最高节省 95% 带宽是 eCDN 的能力描述，并非该模式的测试结果。

### 用途

适合在大型或跨地域网络中检查对等连接和带宽问题，为调整 eCDN 策略提供实际网络数据。

### 证据与限制

默认关闭，须先完成 eCDN 初始配置；模拟仍产生真实网络负载，并非零影响。公告称自 2025 年 12 月 15 日起逐步推出，最长 15 天可见，仅适用于 Enterprise Standard、Enterprise Plus、Enterprise Essentials Plus 和 Education Plus。

[原文](https://workspaceupdates.googleblog.com/2025/12/validate-meet-ecdn-configuration-silent-test.html)

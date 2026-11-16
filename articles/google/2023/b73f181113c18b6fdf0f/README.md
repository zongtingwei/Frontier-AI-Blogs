# Google Meet硬件设备舰队管理更新

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-10-10

管理员现在可按设备列表中的活动筛选条件导出舰队数据，并上传修改后的CSV批量更新设备设置；还可暂时静默设备和外设告警、设置持续时间和备注，并按静默状态筛选。批量更新没有自动回滚方式，管理员应保留干净的旧导出文件，且需具备相应Meet硬件管理权限。

### 用途

适合大规模Meet硬件舰队的集中配置、维护期间告警抑制和设备状态管理，可减少逐台操作。

### 证据与限制

批量更新可能影响数百或数千台设备，原文明确没有自动撤销机制，只能再次上传旧导出文件恢复；该功能暂不支持分配日历，权限要求因操作而异。

[原文](https://workspaceupdates.googleblog.com/2023/10/updates-for-exporting-and-bulk-configuring-google-meet-hardware-devices.html)

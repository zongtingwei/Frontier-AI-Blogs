# 保护受攻击 iOS 设备上的企业数据

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-12-13

Google Mobile Management 增加了检测越狱 iOS 设备并阻止其同步企业数据的设置。管理员需在 Admin console 的 Device Management > Advanced Settings > Security 中启用该功能，且必须先启用 iOS Advanced Mobile Management；设置默认关闭。设备还需安装 Google Device Policy 应用，应用会定期检查越狱状态并通知用户。

### 用途

可作为移动设备管理中的越狱设备访问控制措施，降低企业数据同步风险。

### 证据与限制

该设置只适用于启用相应高级 iOS 管理并安装 Device Policy 应用的环境；博客说明的是访问控制能力，没有给出实际安全效果或误报数据。

[原文](https://workspaceupdates.googleblog.com/2017/12/protect-corporate-data-on-compromised-ios-device.html)

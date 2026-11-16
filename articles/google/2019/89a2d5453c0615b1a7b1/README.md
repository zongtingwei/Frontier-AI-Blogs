# Endpoint verification 支持对 Chrome、Mac 和 Windows 设备的公司数据访问控制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-02-28

博客介绍管理员可为安装 endpoint verification 的桌面设备（Chromebook 及运行 Chrome 浏览器的设备）标记为“批准”或“阻止”，并在 Access Context Manager 中据此配置访问级别，把原先移动设备管理才有的细粒度控制扩展到桌面设备。可设置新注册设备是否需管理员人工审批，批准/阻止操作会在管理控制台生成审计事件。

### 用途

管理员可据此限制丢失或被入侵设备对 G Suite 应用的访问，查看设备清单并按内部标准审批新设备，并可配置审批请求的邮件通知。

### 证据与限制

手动设备审批默认关闭，需在域或 OU 级别启用；单独设备访问控制默认开启；2019 年 2 月 28 日全面推出，适用所有 G Suite 版本。

[原文](https://workspaceupdates.googleblog.com/2019/02/endpoint-verification-corporate-data.html)

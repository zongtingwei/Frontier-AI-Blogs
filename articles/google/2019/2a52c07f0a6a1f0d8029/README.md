# Hangouts Meet 专用固定 IP 地址发布

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-01-31

博客介绍 G Suite 为经典 Hangouts 和 Hangouts Meet 增加一组专用的官方固定 IP 地址，管理员可据此识别 G Suite 视频会议流量，并将来自个人账户的 Hangouts 流量降优先级。文档建议据此为 Meet IP 开放 TCP 和 UDP 端口、避免隧道或 DPI、提供最短互联网路径以降低延迟。2019年2月14日起旧 IP 地址停止使用。

### 用途

供管理员和网络运营者更新防火墙和网络配置，为 Meet 流量开放端口、跳过隧道或 DPI 并优化路径，从而降低视频会议延迟。

### 证据与限制

面向管理员与网络运营者，终端用户不受影响；内容为2019年1月公告，当时旧 IP 于2019年2月14日停用，此变更可能干扰已有的网络优化设置，IP 列表需查阅帮助中心。

[原文](https://workspaceupdates.googleblog.com/2019/01/dedicated-hangouts-meet-ip-addresses.html)

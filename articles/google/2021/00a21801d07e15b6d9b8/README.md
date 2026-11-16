# Google Meet 新增 TLS 网络支持

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-06-16

博客介绍 Google Meet 通过 443 端口使用 TLS 的新网络选项。Meet 会将 SRTP 封装在 TLS 中，以兼容不支持 443 端口 SRTP 的网络环境；该能力当时先在网页端提供，移动端随后推出。使用 443 端口深度包检测的组织需要将相应用户 SNI 加入允许列表，Workspace 与非 Workspace 流量使用博客所述的固定或临时 IP 范围。

### 用途

网络管理员可据此调整防火墙、DPI 和允许列表配置，帮助受限网络中的 Meet 呼叫建立连接。

### 证据与限制

公告称现有 Meet 使用者通常无需更改；移动端支持在当时尚未提供。IP 范围、SNI 要求和发布时间属于该公告时期的部署信息，不能据此确认当前配置。

[原文](https://workspaceupdates.googleblog.com/2021/06/tls-support-for-google-meet.html)

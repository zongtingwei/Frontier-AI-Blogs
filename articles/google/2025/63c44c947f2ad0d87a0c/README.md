# Google Meet 扩展直播质量指标，辅助管理员调整网络

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-26

博客介绍，Meet 为直播观看者记录的审计事件新增了质量指标，帮助管理员了解观看体验，并识别可能改善直播质量的网络配置调整。这些指标同时覆盖 Google 服务器直接传送媒体，以及使用 eCDN 时的对等辅助媒体传送；管理员可通过 Admin SDK 获取，公告当时已开放。

### 用途

可作为排查直播观看质量、比较两种媒体传送路径及确定网络调整方向的参考。

### 证据与限制

原文未提供指标的具体定义、诊断阈值或网络调整后的实测效果。所有 Google Workspace 客户的直播观看者均记录审计事件，但主持直播仍需符合资格的 Workspace 许可。

[原文](https://workspaceupdates.googleblog.com/2025/11/fine-tune-network-meet-live-streaming-metrics.html)

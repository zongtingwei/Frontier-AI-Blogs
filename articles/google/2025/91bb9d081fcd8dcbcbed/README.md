# Google Meet 本地 eCDN API 支持保护直播网络信息

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-01-09

博客介绍 Google Meet 的 eCDN On-Premises API，使客户提供的服务以文本标签替代 IP 地址信息，并加密 SDP 握手内容；密钥不向 Google 提供，客户端所需解密在客户网络内完成。该设计让追踪服务无需访问内部 IP 或子网即可优化节点连接，支持敏感环境使用对等协助的直播分发；当时面向所有 Workspace 客户，2025年1月9日起扩展推出，可能超过15天。

### 用途

可为有内部网络信息保密要求的组织评估 Meet 直播部署提供技术参考，明确自建服务、分组标签和密钥管理的作用。

### 证据与限制

需要管理员配置及客户提供配套服务；带宽降低属于原文描述的潜在收益，没有给出实测节省比例或独立安全评估，隐私保证是官方对该架构的说明。

[原文](https://workspaceupdates.googleblog.com/2025/01/google-meet-ecdn-on-premises-api.html)

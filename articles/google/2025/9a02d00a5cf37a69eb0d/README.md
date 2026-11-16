# Google Meet 硬件支持加入客户端加密会议

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-07-02

博客介绍从 Google Meet 会议室硬件加入客户端加密会议：用户在会议室日程中选会，再用手机或笔记本认证，仅授权会议室进入该场会议。会议室可属于主持人或受邀参与者的组织，无须单独受邀，访问取决于个人身份；官方说明客户端加密使用仅参与者可访问的密钥，使 Google 服务器及其他服务提供商无法解密通话内容。

### 用途

可用于规划会议室参与客户端加密会议的认证流程，并核对身份服务、密钥管理服务和硬件接入条件。

### 证据与限制

当时 Meet 客户端加密限 Enterprise Plus、Education Standard 和 Plus，入会支持所有 Meet 硬件；管理员须配置外部身份及密钥服务，KACLS 须支持 delegate 调用，已配置客户端加密时硬件无须额外配置。

[原文](https://workspaceupdates.googleblog.com/2025/07/join-client-side-encrypted-meetings-from-google-meet-hardware.html)

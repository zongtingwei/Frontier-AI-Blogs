# 通过 Admin console 部署和管理 Google Credential Provider for Windows

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-01-11

Google Credential Provider for Windows（GCPW）现在可在 Admin console 中部署和管理，管理员无需逐台编辑注册表。管理员可下载组织专用安装文件并集中配置离线访问、多账户管理等设置；设备登录时 GCPW 获取并应用这些设置，控制台设置可能需要最多一小时在设备上生效。

### 用途

适合没有标准软件部署工具的组织，用于集中部署 Windows 10 设备登录、2 步验证和单点登录相关配置，并减少逐设备维护。

### 证据与限制

功能面向管理员，终端用户在管理员配置前不会受到影响；Admin console 设置会覆盖注册表设置，已有安装需要设置令牌才能由控制台管理。文章描述的是当时的 GCPW 和 Windows 10 支持范围，不代表当前产品状态。

[原文](https://workspaceupdates.googleblog.com/2021/01/google-credential-provider-windows-admin-console.html)

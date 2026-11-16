# 联系人 API 支持强制使用 SSL

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2012.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2012-12-19

博客介绍 Google Apps 管理员可在控制面板中强制联系人 API 使用 SSL，以增加防范会话劫持和用户冒充的安全性。设置影响 Contacts API、Domain Shared Contacts API 和 Google Apps Profiles API；该选项默认关闭，官方当时计划根据旧版应用的请求情况逐步为域启用。

### 用途

适合管理员提高联系人相关 API 连接的传输安全，并评估旧版联系人应用的兼容性后启用。

### 证据与限制

该设置当时默认关闭，因为部分常用旧版联系人应用不支持 SSL；后续自动启用计划属于博客当时的安排，原文未说明实际执行结果。

[原文](https://workspaceupdates.googleblog.com/2012/12/enforce-ssl-on-contacts-apis.html)

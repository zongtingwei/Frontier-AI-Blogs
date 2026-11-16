# Google Contact Manager 将显示目录中的用户自定义字段

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-03-01

博客介绍 Google Apps 域目录中的用户自定义字段将在 contacts.google.com 的 Contact Manager 中向用户显示，且遵循管理员设置的权限：仅管理员和指定用户可见的字段保持受限，对全域可见的字段则向域内用户展示。管理员可通过 Directory API（支持 Python、Go、Java、Apps Script、PHP 等）创建字段，并用 readAccessType 属性控制可见范围。当时限制包括：Google Apps Sync for Microsoft Outlook 用户无法在全局地址列表中看到自定义字段；新版 Google Contacts 预览尚不支持自定义字段。

### 用途

帮助管理员规划如何在目录中定义并授权自定义字段（如项目、团队、语言），让域内用户在通讯录中直接查到相关信息。

### 证据与限制

信息来自 2016 年官方发布博客，仅描述当时的功能发布；文中所列限制（GAL 不可见、新 Contacts 预览不支持）是当时状态，不代表后续已解决。

[原文](https://workspaceupdates.googleblog.com/2016/03/user-custom-fields-from-directory.html)

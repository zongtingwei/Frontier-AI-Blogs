# Admin SDK 新功能：自定义用户属性与开放全域用户读取权限

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2014.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2014-09-23

博客介绍 Directory API 两项更新：一是可为用户添加自定义属性（如项目、工位号、职级、入职日期），属性支持多种数据类型、单值或多值，可配置为对全域可见或仅管理员和本人可见，定义后可像普通字段一样读写并用于搜索；二是 Directory API 的用户资料读取权限从仅管理员开放给域内所有用户（仍遵循 ACL 和资料共享设置）。

### 用途

帮助开发者构建企业黄页、费用审批、休假管理等应用：用自定义属性扩展用户资料并按自定义字段搜索，或让普通用户读取域内用户资料。

### 证据与限制

描述 2014 年当时的 Admin SDK 功能；自定义属性需先定义 schema，读取权限开放仍受 ACL 和资料共享设置约束。

[原文](https://workspaceupdates.googleblog.com/2014/09/new-features-in-admin-sdk-custom-user.html)

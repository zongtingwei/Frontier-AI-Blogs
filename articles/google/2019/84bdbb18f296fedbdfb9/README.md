# Gmail API 新增语言设置管理方法

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-05-01

博客介绍 Gmail API 新增的管理用户语言设置的方法：应用可在一个 API 内获取和更新用户的 Gmail 显示语言，并可管理任意用户的语言设置。这可替代即将停用的 Admin SDK Email Settings API 中的更新语言设置方法。

### 用途

在迁移或初始配置 Gmail 账户时，管理员和开发者可用这些方法确保每个账户的显示语言正确，并根据用户当前语言定制应用；官方提供从 Email Settings API 迁移的详细指南。

### 证据与限制

该功能当时已对所有域可用、适用于所有 G Suite 版本，但默认关闭且需在用户级启用；旧 Email Settings API 即将停用。

[原文](https://workspaceupdates.googleblog.com/2019/05/new-ways-to-manage-language-settings-gmail.html)

# Google Groups 收紧内外部分类并调整 API 添加外部成员行为

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-24

博客介绍，Google Groups 当时开始推出更严格的内部与外部分类、外部成员视觉提示、邮件展示调整，以及控制谁可添加外部用户的细化设置。为避免同步群组出现问题，管理员通过 Cloud Identity、Admin SDK Directory API 或第三方身份提供商同步添加外部成员时，内部群组设置会自动更新为允许管理员添加外部成员；现有群组按当前成员自动分类，访问权限不变。

### 用途

管理员可据此检查群组分类、外部成员添加权限和身份同步流程，尤其注意 API 操作自动调整群组设置的行为。

### 证据与限制

当时面向全部 Google Workspace 客户，预计2026年7月1日前完成推出。更严格分类不代表 API 会阻止添加外部成员；原文未提供安全事件减少或隐私改善的量化证据。

[原文](https://workspaceupdates.googleblog.com/2026/06/stricter-classifications-for-google-groups-to-enhance-data-security-and-privacy.html)

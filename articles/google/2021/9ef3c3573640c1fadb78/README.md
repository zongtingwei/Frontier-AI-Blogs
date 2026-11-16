# Google Calendar 管理员权限层级支持设置与资源管理分离

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-02-18

博客介绍 Admin console 中 Calendar 权限层级的调整：原先的“All Settings”同时控制日历设置和资源管理，现在新增独立的“Settings”复选框。管理员可据此分别委派建筑与资源管理、会议室洞察查看或日历设置修改权限。

### 用途

适合按职责创建更细粒度的自定义管理员角色，降低授予过宽 Calendar 权限的需要。

### 证据与限制

现有预置角色和自定义角色不会受此次层级变化影响；管理员仍需在 Account > Admin roles > Calendar 中配置权限，功能面向管理员。

[原文](https://workspaceupdates.googleblog.com/2021/02/new-calendar-admin-privilege-hierarchy.html)

# Drive 审计日志显示涉及外部用户的事件

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-03-02

博客介绍管理员现在可在 Drive 审计日志中查看同时涉及本组织和外部组织或用户的事件，例如复制、移动和访问控制列表变更。示例中，外部访客将组织文档复制到其所在组织时，该复制事件会出现在本组织日志中，从而补充此前无法看到的潜在数据外泄线索。

### 用途

适合安全与合规团队追踪外部协作产生的文件操作，调查可能的数据复制或外泄行为。

### 证据与限制

功能只记录具备 Drive 审计日志条件的 Google Workspace 环境，文章没有说明日志保留期限、事件延迟、检测准确率或可见事件的完整范围。终端用户没有新增操作。

[原文](https://workspaceupdates.googleblog.com/2022/03/see-google-drive-events-involving.html)

# 群组成员限制功能正式开放

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-12-15

博客宣布此前开放测试的群组成员限制功能正式开放。管理员以及群组所有者和管理者可限制成员只能来自组织内部或外部，并按服务账号、用户或其他群组等成员类型进行限制；Cloud Identity Groups Memberships API 可用于检查成员状态和发现违规成员。

### 用途

适合用来控制敏感群组的成员边界，并通过 API 检查现有成员是否符合组织规则。

### 证据与限制

功能仅适用于 Enterprise Standard、Enterprise Plus、Education Plus 和 Cloud Identity Premium；其他版本不在支持范围内。博客未说明违规成员的自动处理方式或审计结果。

[原文](https://workspaceupdates.googleblog.com/2021/12/configure-member-restrictions-for-groups.html)

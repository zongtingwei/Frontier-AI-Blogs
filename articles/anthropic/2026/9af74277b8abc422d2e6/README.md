# Claude Enterprise 测试按组共享 Skills

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-13

博客介绍，Claude Enterprise 以 beta 形式支持向整个组共享 skill，项目此前已可按组共享；可共享对象为组织已有组，权限随成员变化，但只计算直接成员，忽略身份提供商的嵌套组。组默认仅管理员可见，管理员需配置发现、共享和成员可见权限，并在 Plugins & skills 中开启 Share with groups；使用自定义角色时，成员角色也须授权。

### 用途

用于按组织组管理技能分发和访问，并明确管理员开启共享所需的设置。

### 证据与限制

功能当时处于 beta；嵌套组不计入访问，自定义角色还可能额外限制成员共享。

[原文](https://claude.com/changelog/share-projects-and-skills-with-groups)

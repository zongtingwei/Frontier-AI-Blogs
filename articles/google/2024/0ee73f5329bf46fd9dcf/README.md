# Google Groups 开放测试版新增“锁定”功能，防止敏感更改

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-12-10

博客介绍管理员可将 Google Group 标记为“Locked（锁定）”，大幅限制对群组属性（如名称和邮箱地址）和成员资格的更改。此功能适合从外部来源同步群组的管理员，防止更改导致与 Entra ID 等第三方工具不同步。群组锁定后，仅超级管理员、群组管理员及含“Locked Groups”条件的群组编辑者可修改名称、描述、邮箱、别名、标签、成员、成员角色、删除群组等；发帖权限、成员可见性等访问与内容审核设置不受影响。功能于2024年12月10日起渐进推送，开放测试版无需额外注册。

### 用途

管理员可用锁定功能保护与外部身份系统同步的群组或敏感群组，避免手动改动造成数据不一致，并可通过 Cloud Identity Groups API（测试版）管理锁定群组。

### 证据与限制

该功能仅面向 Enterprise Standard 和 Plus、Enterprise Essentials Plus、Education Standard 和 Plus 及 Cloud Identity Premium 客户；锁定不影响访问和内容审核设置，也不阻止因现有成员到期导致的成员移除。

[原文](https://workspaceupdates.googleblog.com/2024/12/locked-groups-open-beta.html)

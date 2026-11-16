# Google Meet 硬件管理权限与全组织日历读写权限分离

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-09-17

博客宣布，自2025年10月15日起，“Manage Google Meet hardware and calendars”权限将不再附带组织全部日历的读写权限，但仍可管理 Meet 硬件并为设备分配日历。仅管理硬件的管理员无需操作；若仍需原有的全面日历控制，须在该日期前另行授予 Calendar 应用的“Manage Calendars”权限，以分开授权硬件管理和日历访问。

### 用途

可作为管理员角色审查和权限迁移的依据，识别哪些硬件管理员确实需要全组织日历访问。

### 证据与限制

适用于拥有 Google Meet 硬件的 Workspace 客户，不影响终端用户。单独授予 Manage Calendars 仍会开放组织全部日历的完整读写权限，并非细粒度日历授权。

[原文](https://workspaceupdates.googleblog.com/2025/09/changes-meet-hardware-calendar-admin-privilege.html)

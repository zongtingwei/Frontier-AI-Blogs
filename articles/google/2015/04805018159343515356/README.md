# Google Calendar 网页端和 API 改进活动附件

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2015.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2015-06-23

博客介绍 Google Calendar 活动附件功能从 Labs 转为网页端默认发布。用户可以把 Google Drive 中的会议记录、演示文稿或其他文件附加到日历活动，并向所有受邀者提供；除非管理员禁用了 Google Drive，否则活动中会显示“Add attachment”链接。Drive 还会检查所有受邀者是否有附件访问权限，并在需要时询问是否授予权限；开发者也可以通过 Calendar API 为活动添加 Drive 文件。

### 用途

适合会议协作和日程自动化：组织者可在活动中集中提供材料，系统可辅助处理受邀者的文件访问权限，开发者也能通过 API 创建带附件的活动。

### 证据与限制

原文未说明更广泛的平台支持、权限授予后的具体规则或其他访问控制细节；功能对禁用 Google Drive 的域名不提供。

[原文](https://workspaceupdates.googleblog.com/2015/06/event-attachment-improvements-for.html)

---
article_id: 8bfff6e5611a7c8173b7
source_content_hash: a59509c1a201b792f44a48a601f5f272ed2129a7161dea72f4be904dfee6bedd
generated_at: '2026-11-16T11:10:10+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: a59509c1a201b792f44a
source_anchor: it is actually independent of calendar sharing permissions and it is
  sourced by PeopleAPI
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:10:10+00:00'
  source_content_hash: a59509c1a201b792f44a48a601f5f272ed2129a7161dea72f4be904dfee6bedd
  reading_scope: full_text
---

# Google Calendar 访客列表显示日程委托人图标

博客介绍 Google Calendar 网页版访客列表中，将有日程委托人协助安排日程的负责人旁显示新图标，悬停可查看委托人信息并直接发起聊天。图标显示于活动详情、全屏创建和并排排程视图。该图标并非基于日历共享权限，而是通过 PeopleAPI 的“Assistant”“Admin Assistant”或“Exec Assistant”关系来源，与 Google Contacts 数据一致；多人协助时会显示多个图标。

**阅读价值：**帮助用户快速识别并联系负责人的日程协助人员，简化沟通和活动协调；管理员也可依据文档了解通过 Workspace Admin SDK API 维护这些关系。

**证据与限制：**该功能无管理员控制和最终用户设置；图标信息依赖 PeopleAPI 关系数据，若组织未维护相应人员关系则不会显示；不基于日历共享权限。

[原文](https://workspaceupdates.googleblog.com/2026/07/view-supporting-calendar-delegates-in-meeting-guest-list.html)

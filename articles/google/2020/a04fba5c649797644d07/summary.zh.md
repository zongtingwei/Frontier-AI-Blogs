---
article_id: a04fba5c649797644d07
source_content_hash: 9d409d9d22211ccd6891f90a14fa08cf1ad6833af56bcea521d8ede4e3689c1b
generated_at: '2026-11-16T12:56:03+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 9d409d9d22211ccd6891
source_anchor: OAuth 2.0 authentication support for Google Calendar Interop with Microsoft
  Exchange Online
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:56:03+00:00'
  source_content_hash: 9d409d9d22211ccd6891f90a14fa08cf1ad6833af56bcea521d8ede4e3689c1b
  reading_scope: full_text
---

# Google Calendar Interop 需改用 OAuth 2.0 连接 Microsoft Exchange Online

博客介绍 Google 为 Calendar Interop 与 Microsoft Exchange Online（Microsoft 365）的同步启用 OAuth 2.0 认证支持。因微软计划于2020年10月13日停止支持 Basic Authentication 访问 Exchange Online，使用该功能的客户需在10月13日前在 Admin console 中设置 OAuth 2.0，否则互操作会中断；该变更不影响本地部署的 Exchange。功能自2020年6月23日起逐步推出，对所有 G Suite 客户可用，最终用户功能无变化。

**阅读价值：**提示使用 Calendar Interop 的管理员需手动迁移认证方式的具体期限与设置路径，避免日程同步中断。

**证据与限制：**截止日期与认证要求基于微软当时的公告；仅涉及 Exchange Online，不涉及本地 Exchange。

[原文](https://workspaceupdates.googleblog.com/2020/06/google-calendar-interop-oauth-exchange-online.html)

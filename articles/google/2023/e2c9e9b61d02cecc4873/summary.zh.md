---
article_id: e2c9e9b61d02cecc4873
source_content_hash: e17a5084d19c15278a4974aaf2078a99e2d21dfd679c5f36e688407b116d86b8
generated_at: '2026-11-16T11:53:04+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: e17a5084d19c15278a49
source_anchor: Access to LSAs will be turned off for all Google Workspace accounts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:53:03+00:00'
  source_content_hash: e17a5084d19c15278a4974aaf2078a99e2d21dfd679c5f36e688407b116d86b8
  reading_scope: full_text
---

# Google Workspace 停用 Less Secure Apps 与 Google Sync 的时间线

博客宣布 Google Workspace 将停止支持仅用用户名密码登录的第三方应用（Less Secure Apps，LSA），并停用 Google Sync，要求改用 OAuth。官方报告：LSA 分两阶段关闭——2024年6月15日起管理控制台移除 LSA 设置，已启用用户可继续用到2024年9月30日；此后所有账户关闭密码登录的 CalDAV、CardDAV、IMAP、POP 访问。Google Sync 则于2024年6月15日起新用户无法连接，2024年9月30日起现有用户无法连接。后续更新显示推行多次暂停，2025年4月29日更新宣布 LSA 自2025年5月1日起不再受支持。

**阅读价值：**管理员可据此安排用户和设备（扫描仪、邮件客户端、日历/联系人应用）迁移到 OAuth 或应用专用密码，避免登录中断。

**证据与限制：**需区分：LSA 最终停用日期经多次推迟，2025年4月29日更新定为2025年5月1日，仅针对 LSA；Google Sync 现有用户的断开日期仍为2024年9月30日。个人账户仅移除 IMAP 开关，OAuth 下 IMAP 始终启用，无需操作。

[原文](https://workspaceupdates.googleblog.com/2023/09/winding-down-google-sync-and-less-secure-apps-support.html)

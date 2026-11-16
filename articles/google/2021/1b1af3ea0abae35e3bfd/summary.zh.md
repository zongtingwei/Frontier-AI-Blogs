---
article_id: 1b1af3ea0abae35e3bfd
source_content_hash: 5a0a0fdd4b9597b1cd6c06548c107afaf2788c641f48a3dbbf547a06357bf51c
generated_at: '2026-11-16T12:41:10+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 5a0a0fdd4b9597b1cd6c
source_anchor: all three tools will use the same identifiers for external participants
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:10+00:00'
  source_content_hash: 5a0a0fdd4b9597b1cd6c06548c107afaf2788c641f48a3dbbf547a06357bf51c
  reading_scope: full_text
---

# Meet 质量工具、审计日志与 Reports API 的信息可见性变更

博客介绍对 Meet 质量工具、Meet 审计日志和 Reports API 信息展示方式的更新，三者对外部参与者采用相同标识，便于管理员跟进域内主持的通话。对域内用户，管理员可获取更丰富的信息，包括用户所在国家、IP 地址和会议组织者的邮箱，用于排查连接问题或处理滥用报告；对外部域主持的通话，则改进了参与者信息的遮蔽或隐藏方式，以更好保护外部参与者信息。自2021年2月18日起逐步推出。

**阅读价值：**管理员可借助统一标识跨三个工具追踪通话，并利用新增的国家、IP 和组织者邮箱信息排查连接故障或滥用举报。

**证据与限制：**域内用户的详细信息（国家、IP、组织者邮箱）仅对管理员开放；外部域通话的参与者信息会被遮蔽或完全隐藏；对最终用户无影响；自2021年2月18日起最多15天逐步推出。

[原文](https://workspaceupdates.googleblog.com/2021/02/changes-to-information-visibility-in.html)

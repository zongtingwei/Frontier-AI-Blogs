---
article_id: d42b19798345669fda70
source_content_hash: fe5824161ad7a2d68e6ae4cb0188e89b0d34e4ea99471cde423a6fbfd6477b4a
generated_at: '2026-11-18T03:09:38+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: fe5824161ad7a2d68e6a
source_anchor: When the session maps to a known device, they can also see which device
  it came from
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-18T03:09:38+00:00'
  source_content_hash: fe5824161ad7a2d68e6ae4cb0188e89b0d34e4ea99471cde423a6fbfd6477b4a
  reading_scope: full_text
---

# Google Classroom管理日志新增应用与设备字段

博客介绍Classroom日志在审计与调查工具及安全调查工具中新增Actor application name和User device ID两列，并配合当年10月已提供的Resources列与筛选器，查看事件影响的课程、课业或学生提交等资源。管理员可识别操作来自Classroom用户还是第三方应用；会话映射到已知设备时，还可追踪设备类型、操作系统版本及相关资源。Resources默认显示，新列需通过Manage columns添加。

**阅读价值：**有助于区分人员与连接应用发起的变更，并把创建课业、发布公告等异常活动定位到具体设备和受影响课程资源。

**证据与限制：**该功能无管理员或终端用户控制项，发布时称已面向Rapid与Scheduled Release域提供。适用版本为Education Fundamentals、Standard、Plus及Nonprofits；安全调查工具中的列仅向包含该工具的版本开放，如Education Standard和Plus。

[原文](https://workspaceupdates.googleblog.com/2026/11/more-detail-google-classroom-log-events-admin.html)

---
article_id: a08a9f55319f38efbd9b
source_content_hash: 5b74b1ee29b5c2073549267c9ec318bc4f92a663e02bd9056565fef038cd73ff
generated_at: '2026-11-16T12:41:40+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 5b74b1ee29b5c2073549
source_anchor: hosts can turn "Quick access" on or off. By default, this setting will
  be on
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:40+00:00'
  source_content_hash: 5b74b1ee29b5c2073549267c9ec318bc4f92a663e02bd9056565fef038cd73ff
  reading_scope: full_text
---

# Google Meet 教育版新增“快速访问”会议准入控制

博客介绍为 G Suite for Education 会议的主持人（会议创建者和日历所有者）新增准入安全控制：可在网页版会议中开启或关闭“快速访问”（Quick access）。关闭后，包括同域用户和电话拨入者在内的所有人须敲门请求加入（日历邀请者除外），会内被他人邀请的参与者也须敲门，且仅主持人可拨出。该设置默认开启，无管理员控制，仅限教育版客户使用。

**阅读价值：**帮助教育版教师和主持人控制会议准入，防止外部人员或未受邀者进入课堂会议；同时提示 Chrome 扩展可能导致该设置失效，可据此排查。

**证据与限制：**仅适用于 G Suite for Education 与 G Suite Enterprise for Education，不适用于其他 G Suite 版本；移动端无法更改此设置；博客提到会外置与日历创建会议的支持为后续计划，尚未推出。

[原文](https://workspaceupdates.googleblog.com/2020/09/meet-participan.html)

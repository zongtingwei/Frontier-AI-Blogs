---
article_id: 86b46a1f6b86f66389ab
source_content_hash: 1b2a1b0f425e893c0a9af22790bb4076cc6f0cdc47a0b8de89e886d19858c7b8
generated_at: '2026-11-16T12:42:02+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 1b2a1b0f425e893c0a9a
source_anchor: Create Activity Rules, which are automated rules based on log events
  within the security center investigation tool.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:01+00:00'
  source_content_hash: 1b2a1b0f425e893c0a9af22790bb4076cc6f0cdc47a0b8de89e886d19858c7b8
  reading_scope: full_text
---

# G Suite安全中心新增Activity Rules自动化规则功能

博客介绍G Suite安全中心新增Activity Rules：管理员可基于调查工具中的任意日志事件查询创建自动化规则，触发警报或自动执行修复操作。规则支持监控模式测试（不实际执行动作、不发送警报，但记录日志），并记录触发时间、执行动作、受影响实体的审计日志；规则在管理控制台Security rules列表中查看，触发警报可在alert center调查。该功能默认开启，2019年10月29日起逐步发布，仅限Enterprise、Enterprise for Education和Cloud Identity Premium版本。

**阅读价值：**管理员可据此了解如何用日志事件规则自动检测和修复安全问题、减少手动操作，并通过监控模式评估规则有效性后再启用。

**证据与限制：**仅管理员可用；安全中心功能仅限G Suite Enterprise、G Suite Enterprise for Education和Cloud Identity Premium版本，Basic、Business等版本不可用；信息为2019年发布时的官方博客内容。

[原文](https://workspaceupdates.googleblog.com/2019/10/activity-rules-security-center-investigation-tool.html)

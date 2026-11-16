---
article_id: 0d9a2a40c1e2a492bd82
source_content_hash: 5896bfc36bf3e8a9b24ac3fc188b094bef6ca8c057bb98a00b2f32842a172466
generated_at: '2026-11-16T12:50:04+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 5896bfc36bf3e8a9b24a
source_anchor: The “Team Drives” feature of Google Drive will be renamed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:04+00:00'
  source_content_hash: 5896bfc36bf3e8a9b24ac3fc188b094bef6ca8c057bb98a00b2f32842a172466
  reading_scope: full_text
---

# Team Drives 更名为 shared drives

官方报告称，Google Drive 的 Team Drives 将更名为 shared drives，功能本身不变，名称会在网页、移动端和 Drive File Stream 中逐步更新。依赖 Drive File Stream 内容路径的快捷方式、脚本等需要改用“Shared drives”路径；网页和移动端用户也可能需要更新指向相关内容的桌面快捷方式。

**阅读价值：**适合管理员排查更名带来的路径兼容问题，尤其是依赖 Drive File Stream 路径的脚本、快捷方式和自动化流程。

**证据与限制：**这是当时的名称迁移说明，具体显示时间按平台和发布阶段不同；报告明确要求路径使用带大写 S 的“Shared drives”，否则可能出现链接或脚本失效。

[原文](https://workspaceupdates.googleblog.com/2019/04/shared-drives.html)

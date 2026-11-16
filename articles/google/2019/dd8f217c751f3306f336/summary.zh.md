---
article_id: dd8f217c751f3306f336
source_content_hash: 112ba6d5e48e588709d74c35b994dce721f078f4c9ee3e2dc339e92519c1f487
generated_at: '2026-11-16T12:48:52+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 112ba6d5e48e588709d7
source_anchor: Only allow Drive File Stream on authorized devices
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:51+00:00'
  source_content_hash: 112ba6d5e48e588709d74c35b994dce721f078f4c9ee3e2dc339e92519c1f487
  reading_scope: full_text
---

# Drive File Stream 可限制为仅在公司设备上使用

博客介绍 Drive File Stream 的新管理选项：管理员可限制其仅在授权的公司设备上运行。设置位于 Admin console 的 Apps > G Suite > Settings for Drive and Docs > Features and Applications，并可在组织单位级别启用；该选项默认关闭，适用于所有 G Suite 版本。

**阅读价值：**可作为公司设备管理策略的一部分，减少 Drive File Stream 在非授权设备上的使用。

**证据与限制：**该功能在博客中标为 Beta，并默认关闭；说明只涉及设备授权限制，没有提供安全效果或数据泄露减少的实测结果。

[原文](https://workspaceupdates.googleblog.com/2019/12/dfs-company-owned-devices-only.html)

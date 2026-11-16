---
article_id: 17b3eae6f5fe1d44ef35
source_content_hash: 41d52c8b5bf34a6c434e74d40b9d11e3e86d62c7986f514cbcb71fc9c0b53c4f
generated_at: '2026-11-16T12:41:35+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 41d52c8b5bf34a6c434e
source_anchor: Admins can now remove all users and end selected meetings
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:34+00:00'
  source_content_hash: 41d52c8b5bf34a6c434e74d40b9d11e3e86d62c7986f514cbcb71fc9c0b53c4f
  reading_scope: full_text
---

# 安全调查工具新增“结束所有人会议”操作

博客介绍，管理员可在安全调查工具中移除所有参会者并结束选定会议，可批量处理会议、查找并结束被不当使用的旧会议，或按用户操作设置自动结束规则。结束操作会影响分组讨论室，并阻止没有主持人在场时参加该会议的后续实例；日历受邀者或主持人在会中邀请的用户重新进入时无需敲门，其他用户需要敲门。管理员结束会议还会关闭该会议 ID 后续实例的快速访问，但主持人可以重新开启。

**阅读价值：**适用于排查滥用会议、批量终止组织内会议，以及依据滥用报告等事件自动执行会议处置。

**证据与限制：**该功能当时仅向 Enterprise Plus、Education Standard 和 Education Plus 管理员提供；其他列明版本不可用。功能默认提供，但终端用户没有单独设置。

[原文](https://workspaceupdates.googleblog.com/2021/09/end-meeting-for-all-through-security-investigation-tool.html)

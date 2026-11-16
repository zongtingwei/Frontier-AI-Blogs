---
article_id: 2594d9340fa69127ddbc
source_content_hash: f959a64ac390bcb72b0b2f5523f387d0033b651348653b3df809787c97e3d2f4
generated_at: '2026-11-16T12:45:57+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f959a64ac390bcb72b0b
source_anchor: “from:” will now return files shared with you by the specified email
  address
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:57+00:00'
  source_content_hash: f959a64ac390bcb72b0b2f5523f387d0033b651348653b3df809787c97e3d2f4
  reading_scope: full_text
---

# Google Drive 更新共享文件搜索运算符

博客调整了 Drive 搜索运算符：from: 改为查找指定地址分享给你的文件，to: 改为查找你分享给指定地址的文件，新增 sharedwith: 用于查找指定地址拥有或可查看、评论、编辑的文件；owner: 仍表示指定地址拥有的文件。

**阅读价值：**用户可按分享方向和权限更精确地定位协作文件，使用 sharedwith:、from:、to: 和 owner: 组合搜索。

**证据与限制：**from: 和 to: 搜索不会返回 2021 年 2 月前分享的文件；Vault 管理员的变化另行通知。搜索行为默认更新，博客所述为当时的产品规则。

[原文](https://workspaceupdates.googleblog.com/2021/03/find-files-shared-with-you-using.html)

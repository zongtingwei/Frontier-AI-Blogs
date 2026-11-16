---
article_id: a6e971bef0f177a50037
source_content_hash: 270902481ec2fa8fc0e1e8312f59c1e62aa62baa48ace73ba8096e98ad174f9d
generated_at: '2026-11-16T12:53:23+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 270902481ec2fa8fc0e1
source_anchor: Google deletes the files the user owned within five days
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:21+00:00'
  source_content_hash: 270902481ec2fa8fc0e1e8312f59c1e62aa62baa48ace73ba8096e98ad174f9d
  reading_scope: full_text
---

# 删除用户前可转移 Drive 文件所有权

博客介绍，为防止删除用户时误删 Drive 文件，管理员删除用户时会收到提示，可选择转移该用户拥有文件的所有权。管理员可转移该用户拥有的全部文件，或仅转移其拥有的共享文件。若在未转移文件的情况下删除用户，官方说明 Google 会在五天内删除该用户拥有的文件。

**阅读价值：**帮助管理员在删除用户账户前评估和转移 Drive 文件，避免用户名下文件随账户删除而丢失。

**证据与限制：**功能为逐步推出（Rapid release 和 Scheduled release）；五天删除规则为当时官方公告所述政策。

[原文](https://workspaceupdates.googleblog.com/2014/07/transfer-ownership-of-drive-files.html)

---
article_id: 3e515ae9f56f9bcd2eb9
source_content_hash: 2c468ea244e2d7f18c30db9265620e8272d9c1668f147aa25c27f1f545a363ca
generated_at: '2026-11-16T12:41:01+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 2c468ea244e2d7f18c30
source_anchor: users who haven't viewed the file before will have to use a URL containing
  the resource key
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:01+00:00'
  source_content_hash: 2c468ea244e2d7f18c30db9265620e8272d9c1668f147aa25c27f1f545a363ca
  reading_scope: full_text
---

# 部分 Google Drive 文件链接将加入资源密钥，管理员需在2021年7月23日前做出决策

博客介绍 Google 将对部分 Drive 文件发布安全更新，在共享链接中加入资源密钥（resource key）。更新应用后，此前未查看过文件的用户需使用含资源密钥的 URL 才能访问；已查看过或有直接访问权限的用户不受影响。管理员可使用 Alert Center 查看受影响范围，并应在2021年7月23日前决定更新如何应用；受影响的终端用户从7月26日起收到通知，可在9月13日前决定文件的处理方式。

**阅读价值：**管理员可评估组织内受影响的用户和文件数量并提前选择应用方式；开发者可确认 Drive API 中 type=domain 或 type=anyone 且 withLink=true（v2）或 allowFileDiscovery=false（v3）的权限项可能需要资源密钥才能访问。

**证据与限制：**教育客户用户默认无法将文件排除在更新之外；个人账户用户可选择移除更新，截止2021年9月13日；YouTube 也同步推出类似更新。

[原文](https://workspaceupdates.googleblog.com/2021/06/drive-file-link-updates.html)

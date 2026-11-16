---
article_id: c4ae98ef16b31d398c65
source_content_hash: 22bfc7305e1261af7f534be16f776c92cd67a9ec73f2e80f8c7cc63b5b5c43a9
generated_at: '2026-11-16T12:56:06+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 22bfc7305e1261af7f53
source_anchor: Remotely block the device and wipe the account specific offline content
  cache
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:56:06+00:00'
  source_content_hash: 22bfc7305e1261af7f534be16f776c92cd67a9ec73f2e80f8c7cc63b5b5c43a9
  reading_scope: full_text
---

# Drive File Stream 纳入设备管理以加强企业数据控制

博客介绍 Google 在 Google Cloud Next '19 上宣布将 Drive File Stream 的控制整合进设备管理界面。管理员可查看设备上 Drive File Stream 的状态（离线缓存大小、软件版本、上次同步时间等），将使用限制为公司自有设备，并在设备丢失时远程封禁设备并清除账户专属离线缓存。

**阅读价值：**管理员可在管理控制台的 Devices 部分查看和管理 Drive File Stream 信息，配置设备手动审批，或在设备丢失或不再允许使用时一键封禁并清除缓存数据。

**证据与限制：**仅限管理员使用；限制公司自有设备的功能发布时尚未上线（2019 年 7 月更新称仍在开发中，2019 年 12 月更新称已可用）；默认情况下设备无需批准即可使用 Drive File Stream，限制设置为默认关闭。

[原文](https://workspaceupdates.googleblog.com/2019/04/control-drive-file-stream-wipe-cache.html)

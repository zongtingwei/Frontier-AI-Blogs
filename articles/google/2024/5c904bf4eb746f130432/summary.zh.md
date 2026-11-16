---
article_id: 5c904bf4eb746f130432
source_content_hash: 3bc3ea63871266b3698f1a9f37d2136156d804f6f08b71fd851d351821fa8e0e
generated_at: '2026-11-16T12:45:03+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3bc3ea63871266b3698f
source_anchor: we are removing the “deprovisioned” state from the Admin console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:02+00:00'
  source_content_hash: 3bc3ea63871266b3698f1a9f37d2136156d804f6f08b71fd851d351821fa8e0e
  reading_scope: full_text
---

# Google Meet 硬件设备移除“已取消配置”状态显示

博客介绍，随着 2021 年推出的 enrollment privilege 可限制组织内谁能注册或重新注册 Google Meet 硬件设备，Admin console 将移除“deprovisioned（已取消配置）”状态。管理员之后不会在设备状态页看到该状态，也不能按这些标签筛选。管理员可在 Google Meet hardware 的 Service Settings 中开启 Require enrollment privilege，以防止未经授权的重新注册；普通终端用户无需操作。

**阅读价值：**管理员可改用注册权限控制设备重新注册，减少依赖旧的设备状态标签，并简化设备状态页筛选。

**证据与限制：**该变化面向所有 Google Workspace 客户且博客标为立即可用，但它只改变状态显示和管理方式，不代表设备注册流程或授权策略自动完成迁移。

[原文](https://workspaceupdates.googleblog.com/2024/04/changes-to-deprovisioned-status-google-meet-hardware-devices.html)

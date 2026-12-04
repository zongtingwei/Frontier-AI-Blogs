---
article_id: 025d4964d2434f5c3508
source_content_hash: ae76a18dbf706aa7774494e4384125b769d592960ada7a18fb01ba9456d4c62e
generated_at: '2026-12-04T12:17:18+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: ae76a18dbf706aa77744
source_anchor: Admins on Team and Enterprise plans can now require
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:18+00:00'
  source_content_hash: ae76a18dbf706aa7774494e4384125b769d592960ada7a18fb01ba9456d4c62e
  reading_scope: full_text
---

# Claude Code 远程控制可要求受信任设备

博客介绍，当时 Team 和 Enterprise 计划的管理员可在测试版中要求成员使用已验证设备进行 Claude Code Remote Control，Owner 需在组织设置的 Capabilities > Remote sessions 中开启 Require trusted devices。启用后，成员必须先验证设备，才能远程查看或引导本地 Claude Code 会话；若设置了 DISABLE_TELEMETRY 或 DO_NOT_TRACK，则须取消设置才能继续使用 Remote Control。

**阅读价值：**为当时需要管控远程会话入口的企业提供了设备验证选项，并明确了启用路径及与环境变量相关的使用前提。

**证据与限制：**功能处于测试版，仅面向 Team 和 Enterprise 计划并需 Owner 开启；组织强制启用后，相关遥测或防跟踪环境变量不能继续保持设置。

[原文](https://claude.com/changelog/trusted-devices-remote-control)

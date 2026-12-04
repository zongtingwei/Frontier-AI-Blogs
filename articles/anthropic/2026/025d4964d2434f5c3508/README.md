# Claude Code 远程控制可要求受信任设备

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-25

博客介绍，当时 Team 和 Enterprise 计划的管理员可在测试版中要求成员使用已验证设备进行 Claude Code Remote Control，Owner 需在组织设置的 Capabilities > Remote sessions 中开启 Require trusted devices。启用后，成员必须先验证设备，才能远程查看或引导本地 Claude Code 会话；若设置了 DISABLE_TELEMETRY 或 DO_NOT_TRACK，则须取消设置才能继续使用 Remote Control。

### 用途

为当时需要管控远程会话入口的企业提供了设备验证选项，并明确了启用路径及与环境变量相关的使用前提。

### 证据与限制

功能处于测试版，仅面向 Team 和 Enterprise 计划并需 Owner 开启；组织强制启用后，相关遥测或防跟踪环境变量不能继续保持设置。

[原文](https://claude.com/changelog/trusted-devices-remote-control)

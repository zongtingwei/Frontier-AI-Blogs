# Console API 密钥权限调整：仅可查看与测试遥测目的地

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-16

博客介绍 Console API 密钥（包括 Admin API 密钥）的权限变更：现在只能查看和测试遥测目的地，不能再添加、修改或删除。进行这些更改需使用 Console 中的 OpenTelemetry 设置、以管理员身份运行 ant auth login --admin --profile otel-setup，或使用服务账号的 org:admin token。

### 用途

帮助管理员了解 API 密钥权限边界，配置或修改遥测目的地时选择正确的操作途径。

### 证据与限制

仅为当时官方 changelog 的权限说明，具体命令用法需以最新官方文档为准。

[原文](https://claude.com/changelog/api-keys-view-telemetry-destinations)

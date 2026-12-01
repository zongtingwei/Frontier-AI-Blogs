# 发现并修复服务器固件中存在18年的漏洞

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-30

博客介绍 Claude 发现了 UEFI 服务器固件中存在18年的漏洞，并开发了补丁，经团队验证后提交给 EDK II 维护者，其精炼版本于10月15日合并进 EDK II 参考代码。官方报告称正在与 TianoCore 及 AMI、Insyde、AMD、Intel、Dell、Supermicro 等厂商协调披露与修复。

### 用途

了解 UEFI 固件漏洞的披露流程，以及为何修复难以到达已部署机器：固件由多层构成，由不同方分别构建，修复需向下游厂商固件和产品线逐层推进。

### 证据与限制

博客未给出漏洞的具体技术细节、受影响型号或 CVE 编号；补丁仅在 EDK II 参考代码中合并，实际部署依赖各厂商下游更新，时间未定。

[原文](https://www.anthropic.com/research/server-firmware-vulnerability)

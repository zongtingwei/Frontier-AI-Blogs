---
article_id: 21894885e9a508e5d498
source_content_hash: 51b7f9f3b2a34efca3ab2d881133306bc36702799cad7cafd1ec33de5015d3bf
generated_at: '2026-12-01T04:38:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 51b7f9f3b2a34efca3ab
source_anchor: Claude developed a patch, which our team verified and shared with EDK
  II’s maintainers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-01T04:38:02+00:00'
  source_content_hash: 51b7f9f3b2a34efca3ab2d881133306bc36702799cad7cafd1ec33de5015d3bf
  reading_scope: full_text
---

# 发现并修复服务器固件中存在18年的漏洞

博客介绍 Claude 发现了 UEFI 服务器固件中存在18年的漏洞，并开发了补丁，经团队验证后提交给 EDK II 维护者，其精炼版本于10月15日合并进 EDK II 参考代码。官方报告称正在与 TianoCore 及 AMI、Insyde、AMD、Intel、Dell、Supermicro 等厂商协调披露与修复。

**阅读价值：**了解 UEFI 固件漏洞的披露流程，以及为何修复难以到达已部署机器：固件由多层构成，由不同方分别构建，修复需向下游厂商固件和产品线逐层推进。

**证据与限制：**博客未给出漏洞的具体技术细节、受影响型号或 CVE 编号；补丁仅在 EDK II 参考代码中合并，实际部署依赖各厂商下游更新，时间未定。

[原文](https://www.anthropic.com/research/server-firmware-vulnerability)

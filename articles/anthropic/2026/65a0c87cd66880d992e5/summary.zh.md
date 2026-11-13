---
article_id: 65a0c87cd66880d992e5
source_content_hash: 26639c87eed79e3fa55aa035a8fec61d9ce864058056f91ed3d7f348019454ba
generated_at: '2026-11-13T06:24:30+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 22e813c50a24c2
source_anchor: By maintaining context across code, configuration, and application
  behavior, Claude Mythos Preview identified a security gap
validation: schema, Chinese text, exact source anchor, source version
---

# Comcast 与 Booz Allen 如何使用 Claude Mythos 发现利用链并保护代码库

文章介绍两家公司通过 Project Glasswing 使用 Claude Mythos，跨代码、配置与运行行为追踪传统扫描工具遗漏的漏洞。Comcast 在覆盖258个关键系统的评估中发现认证绕过问题，经工程师在运行中的应用上验证后修复；Booz Allen 则跨两种语言追踪未受保护的启动安全密钥，发现可绕过设备锁定或擦除机制的漏洞。案例强调，模型扩大了检查范围，但候选发现仍须人工验证、去重和分派。

**阅读价值：**为安全团队提供跨组件审查的具体思路，并明确区分候选发现、已确认漏洞与目标环境中可实际利用的漏洞，有助于设计验证和修复流程。

**证据与限制：**证据来自官方整理的企业案例，未提供完整漏洞细节或独立对照评估；审查提速与人力节省属于企业自报，不能外推为所有代码库的效果。

[原文](https://claude.com/resources/articles/how-comcast-booz-allen-use-claude-mythos-to-secure-their-codebases)

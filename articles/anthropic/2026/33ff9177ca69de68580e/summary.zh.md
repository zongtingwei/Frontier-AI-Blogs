---
article_id: 33ff9177ca69de68580e
source_content_hash: b0ad32eed0e7a2bc643c85bdec7527679ce8070377a16b65c26baf5ea5e3daab
generated_at: '2026-11-13T06:51:14+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 19c86e27033f6f
source_anchor: Around 50 agents worked autonomously and in parallel to scan the systems
  for security vulnerabilities
validation: schema, Chinese text, exact source anchor, source version
---

# 艾伯塔省政府使用 Claude 排查与修复政务系统漏洞

文章介绍艾伯塔省政府使用 Claude Code、Opus 和 Sonnet 审查政务系统，官方案例称约50个并行代理在20小时内评估了4.66亿行代码。流程先由规则引擎标记问题，再由模型复核并定位文件与行号；修复、补充测试及部分旧系统重建均在工程师审核批准后上线。团队还建立持续安全审查代理，而将185个旧应用整合为16个可复用应用属于后续计划。

**阅读价值：**为大型遗留系统治理提供流程参考，包括规则筛查与模型复核结合、发现定位、先补测试再修复，以及保留人工发布审批。

**证据与限制：**扫描规模和耗时来自案例报告，传统方式需约6.5年是团队估算；文中未给出漏洞数量、误报漏报率或独立验证，扫描完成不等于所有安全问题已解决。

[原文](https://www.anthropic.com/news/alberta-government-claude-cybersecurity)

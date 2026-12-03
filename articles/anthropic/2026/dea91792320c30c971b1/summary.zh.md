---
article_id: dea91792320c30c971b1
source_content_hash: 4f36bb001deed21cdb5e281ff607b5ca210dd0a8427f696f99c056f7fc50c82e
generated_at: '2026-12-03T01:52:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4f36bb001deed21cdb5e
source_anchor: rediscovered 11 out of 21 bugs without Claude being provided any hints
  or information
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:52:54+00:00'
  source_content_hash: 4f36bb001deed21cdb5e281ff607b5ca210dd0a8427f696f99c056f7fc50c82e
  reading_scope: full_text
---

# 用 LLM 发现逻辑漏洞：简单代理式代码审查优于复杂工具链

博客介绍 Anthropic 团队用 LLM 检测逻辑漏洞（即违反程序不变量的软件缺陷）的多项方法，并构建了取自 SQLite、zstd、brotli 和 image-png 历史修复记录的 21 个逻辑漏洞基准。测试显示，无提示的盲测中 agentic code review 重新发现 11/21 个漏洞，非形式正确性证明发现 8 个，而 LLM 辅助模糊测试和符号执行在盲测中均为零。团队还用这些方法在 Caliptra、macOS、Rust 编译器和 eBPF 验证器中发现未知漏洞，包括 CVE-2026-11835、CVE-2026-43783 和 CVE-2026-98041。

**阅读价值：**安全团队可据此在引入专用工具前先采用 agentic code review 和非形式正确性证明两种简单方法审查自己的代码库；基准与评分方式（对比补丁前后行为差异）也可复用于评估漏洞发现能力。

**证据与限制：**评测基于历史漏洞，部分模型可能记忆训练数据中的漏洞，博客通过对比记忆率与重发现率做了缓解但无法完全排除；基准外的发现由 LLM judge 验证并去重，其中 127 个漏洞尚在报告流程中；实验均针对过时版本的代码，结果反映当时模型能力，不代表未来模型表现。

[原文](https://www.anthropic.com/research/finding-logic-bugs)

# 用 LLM 发现逻辑漏洞：简单代理式代码审查优于复杂工具链

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-02

博客介绍 Anthropic 团队用 LLM 检测逻辑漏洞（即违反程序不变量的软件缺陷）的多项方法，并构建了取自 SQLite、zstd、brotli 和 image-png 历史修复记录的 21 个逻辑漏洞基准。测试显示，无提示的盲测中 agentic code review 重新发现 11/21 个漏洞，非形式正确性证明发现 8 个，而 LLM 辅助模糊测试和符号执行在盲测中均为零。团队还用这些方法在 Caliptra、macOS、Rust 编译器和 eBPF 验证器中发现未知漏洞，包括 CVE-2026-11835、CVE-2026-43783 和 CVE-2026-98041。

### 用途

安全团队可据此在引入专用工具前先采用 agentic code review 和非形式正确性证明两种简单方法审查自己的代码库；基准与评分方式（对比补丁前后行为差异）也可复用于评估漏洞发现能力。

### 证据与限制

评测基于历史漏洞，部分模型可能记忆训练数据中的漏洞，博客通过对比记忆率与重发现率做了缓解但无法完全排除；基准外的发现由 LLM judge 验证并去重，其中 127 个漏洞尚在报告流程中；实验均针对过时版本的代码，结果反映当时模型能力，不代表未来模型表现。

[原文](https://www.anthropic.com/research/finding-logic-bugs)

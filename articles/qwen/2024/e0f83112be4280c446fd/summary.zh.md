---
article_id: e0f83112be4280c446fd
source_content_hash: 6f35318a28c8459c909184a1dfb9df4482f42a85ef3e0cbc91a94da3ad180873
generated_at: '2026-11-16T12:54:03+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6f35318a28c8459c9091
source_anchor: CodeQwen1.5-7B has been pretrained with around 3 trillion tokens of
  code-related data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:02+00:00'
  source_content_hash: 6f35318a28c8459c909184a1dfb9df4482f42a85ef3e0cbc91a94da3ad180873
  reading_scope: full_text
---

# CodeQwen1.5-7B 代码模型发布与能力评测

博客介绍 Qwen 团队发布的开源代码模型 CodeQwen1.5-7B 及其 Chat 版本，预训练使用约 3 万亿 token 代码相关数据，支持 92 种编程语言和最长 64K token 上下文。官方评测称其在 HumanEval（0-shot 51.8）等基础代码生成、MultiPL-E 多语言、SWE Bench（0.89，超过 ChatGPT-3.5）、CodeEditorBench（7B 规模 SOTA）及 Spider/Bird Text-to-SQL 上表现突出，在 LiveCodeBench 上位列开源模型前列。

**阅读价值：**可用于了解该模型的基础代码生成、长上下文、代码编辑与 SQL 能力的官方评测数据与对比基线，并了解其可通过 Transformers、vLLM、llama.cpp、Ollama 等方式使用。

**证据与限制：**所有性能数字均为官方自报评测结果；博客自述预训练语料可能含 LeetCode 数据，可能影响 LiveCodeBench 成绩；SQL 排名基于 DIN-SQL 提示方法；模型于 2024 年 4 月发布，不代表当前最优水平。

[原文](https://qwenlm.github.io/blog/codeqwen1.5)

---
article_id: 467a71bde20b94afd467
source_content_hash: 88d45d2dd5b39bd3bfe66033fac0f0ca1ab7cfda15c3ec61bc0bbf8973d5fbf2
generated_at: '2026-12-16T12:53:59+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 88d45d2dd5b39bd3bfe6
source_anchor: Our LLM filters evaluate code quality from four dimensions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:59+00:00'
  source_content_hash: 88d45d2dd5b39bd3bfe66033fac0f0ca1ab7cfda15c3ec61bc0bbf8973d5fbf2
  reading_scope: full_text
---

# Seed-Coder开源：以LLM筛选构建代码训练数据

字节跳动Seed团队介绍以模型为中心的代码数据管线，用LLM从可读性、模块化、清晰度和可复用性筛选数据，并以1.3B评分器扩展GitHub代码处理，构建6万亿token预训练语料及1.2万亿token网页代码数据。基于该管线训练的8B Seed-Coder包含Base、Instruct和Reasoning版本；官方报告称其在SWE-bench Verified解决率为19.2%，IOI'2024得分146.5，Codeforces ELO为1553。

**阅读价值：**提供代码预训练数据筛选、指令数据构造及LongCoT强化学习的具体流程，可用于设计低人工依赖的数据管线和复现小规模代码模型训练。

**证据与限制：**性能和消融结果均为团队自报，博客仅展示部分评测。模型仅用6万亿代码token预训练，官方明确指出其通用自然语言理解和广泛任务能力有限，不能据此推断通用模型水平。

[原文](https://seed.bytedance.com/en/blog/seed-coder-open-sourced-llm-based-code-data-building-method-validated)

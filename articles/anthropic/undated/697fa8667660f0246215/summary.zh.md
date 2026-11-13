---
article_id: 697fa8667660f0246215
source_content_hash: 3c19f09e6a0dc7e2db1b63f3683e720cb5778665478bb8059506194f9ac2a5de
generated_at: '2026-11-13T08:09:45+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 166abda55496cc
source_anchor: Claude then analyzes inconsistent findings and extracts insights from
  unstructured data.
validation: schema, Chinese text, exact source anchor, source version
---

# Kai 借助 Claude 实现主动安全暴露管理

文章介绍 Kai 将 Claude 作为安全分析层，通过 Amazon Bedrock 接入，并以确定性算法先清洗、去重和验证数据，再由智能体关联扫描结果、资产与威胁情报，生成修复方案。企业报告曾在20小时内调查分流2.5亿项漏洞；另一客户案例在不足一小时内处理250万项软件成分分析发现，并将其中99.5%判为误报。

**阅读价值：**为安全智能体设计提供具体参考，包括模型前的数据处理、按任务选择 Sonnet 或 Opus，以及将分析、工单、修复与验证连成流程。

**证据与限制：**规模、误报比例和节省工时均来自企业报告，未披露独立标注、漏报率或完整评测方法；生成修复方案与阻止真实攻击不能视为同一结果。

[原文](https://claude.com/customers/kai)

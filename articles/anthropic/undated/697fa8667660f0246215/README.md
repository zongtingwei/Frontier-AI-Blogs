# Kai 借助 Claude 实现主动安全暴露管理

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Kai 将 Claude 作为安全分析层，通过 Amazon Bedrock 接入，并以确定性算法先清洗、去重和验证数据，再由智能体关联扫描结果、资产与威胁情报，生成修复方案。企业报告曾在20小时内调查分流2.5亿项漏洞；另一客户案例在不足一小时内处理250万项软件成分分析发现，并将其中99.5%判为误报。

### 用途

为安全智能体设计提供具体参考，包括模型前的数据处理、按任务选择 Sonnet 或 Opus，以及将分析、工单、修复与验证连成流程。

### 证据与限制

规模、误报比例和节省工时均来自企业报告，未披露独立标注、漏报率或完整评测方法；生成修复方案与阻止真实攻击不能视为同一结果。

[原文](https://claude.com/customers/kai)

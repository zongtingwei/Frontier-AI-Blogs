---
article_id: c9f129f3c5302e32cbc0
source_content_hash: bbf2efbf47cc09fd26a5d44932d2f16c18b1c3730a189deaa5a0f6aa06267c40
generated_at: '2026-11-13T06:20:06+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: bbf2a3405ed436
source_anchor: When we gave the agents access to gget virus, accuracy rose above 90%
  for all agents
validation: schema, Chinese text, exact source anchor, source version
---

# 为生物学智能体铺平道路

文章以 NCBI Virus 序列检索说明生物数据基础设施对智能体可靠性的影响：VirBench 包含覆盖40种病原体的120项查询，受测系统平均准确率为16.9%至91.3%，重复运行还会产生不同结果。加入协调多个接口、处理分页和过滤的确定性工具 gget virus 后，各系统准确率均超过90%，最高达到99.7%，运行间差异大幅减少。案例进一步展示，遗漏序列可能改变疫情起源时间估计和抗体靶区变异分析。

**阅读价值：**为生物数据代理建设提供研究参考：把查询语义、完整分页、元数据处理和可审计日志封装成确定性工具，并单独验证检索结果对下游分析的影响。

**证据与限制：**结果来自特定病毒数据库、查询集和模型配置，不能泛化为所有生物任务；抗体靶区分析并非疗效实验，检索准确率接近100%也不等于完整科研流程可靠。

[原文](https://www.anthropic.com/research/agents-in-biology)

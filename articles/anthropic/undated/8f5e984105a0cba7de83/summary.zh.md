---
article_id: 8f5e984105a0cba7de83
source_content_hash: 1a1953adad97d50a5eef0a26e546afbee2b5725ae2b966b0533a35269622835a
generated_at: '2026-11-13T08:05:20+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ea2ec57ee9999b
source_anchor: We rely a lot on structured output, which lets us run evals against
  deterministic results
validation: schema, Chinese text, exact source anchor, source version
---

# Rocket Money 访谈：构建能够修复自身自动化代码的智能体

访谈介绍基于 Claude 的短信财务助手 Rowan：请求先经分类器分流给单一职责子智能体，再统一整理回复。团队主张将重复操作固化为脚本，流程因网站变化失效时再由智能体诊断修复，并重新转回程序执行。其质量控制结合结构化输出、确定性评估、请求范围限制和操作结果分类，失败或关键决策交由人工处理。

**阅读价值：**为高可靠消费级智能体提供架构参考，重点是将明确流程与模型判断结合，通过职责拆分提高故障定位能力，并为失败操作设计人工接管路径。

**证据与限制：**准确率100%是团队要求，不是已验证结果；测试用户中未见明显幻觉是受访者报告，缺少样本量与独立评估。Gmail 免费试用追踪和应用内入口在当时尚待推出，模型进步幅度属于假设。

[原文](https://claude.com/customers/rocket-money-qa)

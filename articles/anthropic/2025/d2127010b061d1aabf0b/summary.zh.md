---
article_id: d2127010b061d1aabf0b
source_content_hash: f56a45e4a8bf692d15dfdf73fc236c9035d817899d94aed32dc69c62e87fcc86
generated_at: '2026-11-13T07:30:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 89ffffc6a8186d
source_anchor: The reasoning Claude performs with the “think” tool is less comprehensive
validation: schema, Chinese text, exact source anchor, source version
---

# “think”工具：让Claude在复杂工具调用中暂停思考

文章研究为Claude 3.7 Sonnet增加“think”工具，使其在多步调用中专门分析新信息、检查规则并决定后续行动。官方τ-bench评测中，航空场景结合优化提示后，单次成功指标由0.370升至0.570；零售场景仅加工具则由0.783升至0.812。页面后续更新说明，extended thinking已有改进，多数场景更推荐使用该功能。

**阅读价值：**为复杂智能体提供在行动之间检查信息与规则的设计参考，并说明应以重复试验全部成功的pass^k衡量一致性，避免与至少一次成功的pass@k混淆。

**证据与限制：**收益依赖模型、领域和提示设置，会增加提示及输出token；原文未发现简单指令或非顺序调用获益，历史“think”方案不应忽略页面更新后的建议。

[原文](https://www.anthropic.com/research/claude-think-tool)

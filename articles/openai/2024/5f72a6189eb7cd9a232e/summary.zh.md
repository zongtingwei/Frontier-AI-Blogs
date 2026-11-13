---
article_id: 5f72a6189eb7cd9a232e
source_content_hash: 607d9d712a07cd7ae5ad647ca08966af890afa971cdf7d1592e0354336ff5b22
generated_at: '2026-11-13T07:36:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ce0501fb0e72f7
source_anchor: a smaller GPT model that was able to deliver similarly performing results
  but with 60% fewer tokens.
validation: schema, Chinese text, exact source anchor, source version
---

# Indeed 使用 OpenAI 为大规模职位推荐补充个性化理由

文章介绍 Indeed 为 Invite to Apply 增加 GPT 生成的个性化说明，解释候选人的经历为何匹配职位，并通过数据增强、人工标注和小模型微调降低规模化成本。企业报告，微调模型保持相近表现时减少60%的 token 消耗，多阶段实验逐步扩展至每日近两千万条消息；相较传统版本，申请启动量提高20%，名为“下游成功”的指标提高13%。

**阅读价值：**展示在已有推荐算法之上增加可解释文本的实践，以及通过 A/B 测试、标注评估和模型微调平衡业务效果与推理成本的方法。

**证据与限制：**成效来自企业报告，原文未完整定义“下游成功”或提供统计细节；13%的提升不能直接改写为录用人数增长13%，结果也仅适用于所述推荐实验。

[原文](https://openai.com/index/indeed)

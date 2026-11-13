---
article_id: cf1134280999fed071d2
source_content_hash: 9016946fb80e38bb4b68cde290b1777923f9381ca9d2b0d8d4d63def1768899d
generated_at: '2026-11-13T07:45:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c65d6c471e201
source_anchor: we wanted a way to measure how much our data filters were affecting
  the bias
validation: schema, Chinese text, exact source anchor, source version
---

# DALL·E 2 的预训练风险缓解措施

文章介绍三类数据层面的措施：过滤暴力与色情图像、通过重加权缓解过滤引入的偏差，以及删除近重复图像以减少训练图像复现。GLIDE 对照实验显示过滤减少露骨内容，却可能加剧性别偏差；重加权改善了相关代理指标。去重移除近四分之一数据后，人类评价略有提升，模型在5万条训练提示及对应生成图像的近邻检查中未发现复现。

**阅读价值：**为大规模生成模型的数据治理提供具体方法，也展示安全过滤、分布偏移和记忆行为之间需要共同评估的关系。

**证据与限制：**关键词频率只是偏差代理指标，重加权不等于消除原有偏见；有限测试中未发现复现不保证彻底杜绝记忆，过滤也误删了大量合规图像。

[原文](https://openai.com/index/dall-e-2-pre-training-mitigations)

---
article_id: 1a10f1676d46fc01a909
source_content_hash: 1329f79dab31d4785390c136c86e26f8e321310a100a244dbaa02bab58d9befa
generated_at: '2026-12-03T01:52:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1329f79dab31d4785390
source_anchor: As a first step, I provide more transparency into pretraining progress
  at OpenAI.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:52:51+00:00'
  source_content_hash: 1329f79dab31d4785390c136c86e26f8e321310a100a244dbaa02bab58d9befa
  reading_scope: full_text
---

# OpenAI 博客提出以困惑度衡量 AI 进展并建议行业安全限速标准

博客主张将困惑度（或交叉熵损失）作为跨模型开发者比较预训练进展的共享指标，并公开 OpenAI 内部困惑度测量：GPT-3.5 约 0.99、GPT-4 约 0.91，低于 0.8 时出现网络安全和数学等领域的涌现能力，达到约 0.76 的模型开始产出突破性数学结果。作者据此建议行业基于困惑度等测量建立共同开发上限和透明度标准，并预测进入约 0.68-0.7 的对数困惑度区间时会出现新的变革性能力。

**阅读价值：**了解困惑度与模型能力的对应关系及 OpenAI 公布的具体数值；文中列出的指标局限（跨实验室数据集不一致、与任务脱节、未计入思维链推理、未知熵下限）可用于评估该指标作为安全基准的适用性。

**证据与限制：**这是 OpenAI 作者的观点文章，能力描述基于其内部数据集测量，外部无法直接核验；涌现能力与特定困惑度阈值的对应关系作者也承认并非先验可确定；2027 年出现预训练突破的预测属推测，非已验证结果。

[原文](https://openai.com/index/perplexity-and-intelligence)

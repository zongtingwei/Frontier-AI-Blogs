---
article_id: ae0ec71fdcb44d6548b3
source_content_hash: e2cb69e110edba48ef517f17eeca57744d51acc54295b079025be3d3a6b44743
generated_at: '2026-11-13T06:49:37+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 31392af219e3ef
source_anchor: The general-purpose weights are temporarily frozen.
validation: schema, Chinese text, exact source anchor, source version
---

# 为 AI 模型中的双重用途知识设置可移除开关

文章介绍初步研究方法 GRAM：在 Transformer 各层加入按知识类别划分的辅助模块，遇到双重用途数据时冻结通用权重，仅更新对应模块，以便训练后移除或保留相关能力。研究在合成故事、真实文本混合数据及5000万至50亿参数模型上测试，报告移除模块的效果接近预训练数据过滤，且未降低通用表现。四类模块可组合成16种配置，对少量恶意数据微调恢复能力的抵抗效果也接近过滤基线。

**阅读价值：**为研究可配置的知识访问控制、预训练梯度路由，以及与数据过滤和训练后遗忘的比较提供方法参考。

**证据与限制：**未用于 Claude 生产模型，也未在前沿规模或生产训练流程验证；评估主要测量下一词元预测，而非真实下游任务，知识与通用能力能否彻底分离仍是开放问题。

[原文](https://www.anthropic.com/research/off-switch-dual-use)

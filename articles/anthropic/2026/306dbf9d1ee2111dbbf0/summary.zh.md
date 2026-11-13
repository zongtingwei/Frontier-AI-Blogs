---
article_id: 306dbf9d1ee2111dbbf0
source_content_hash: 8d481e073b56a8a4793c6b34b5d54f01a03c26673101b4bc02fdd0bdb88b9295
generated_at: '2026-11-13T06:50:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1d3136db0d4909
source_anchor: GRAM produces all five from one run and switches between them by deleting
  weights at inference.
validation: schema, Chinese text, exact source anchor, source version
---

# 模块化预训练实现能力访问控制

文章提出梯度路由辅助模块 GRAM，通过在预训练中选择性更新通用权重和领域模块，将敏感知识尽量隔离，使单次训练的模型可切换多种能力配置。实验覆盖合成故事及病毒学、网络安全等双重用途数据，在 5,000 万至 50 亿参数尺度上接近分别过滤数据训练的模型；组合能力和标签不完整实验还显示其相对 LoRA 的潜在优势。

**阅读价值：**为按领域实施模型能力访问控制提供研究参考，并给出与数据过滤、LoRA 和事后遗忘方法比较的实验思路。

**证据与限制：**研究尚未用于生产模型，主要采用损失指标，未验证前沿规模或下游危险任务效果；规模优势是相对基线而言，大模型被移除能力的绝对水平仍可能更高，能力纠缠问题也未解决。

[原文](https://alignment.anthropic.com/2026/modular-pretraining)

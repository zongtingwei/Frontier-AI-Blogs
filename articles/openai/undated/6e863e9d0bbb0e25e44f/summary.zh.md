---
article_id: 6e863e9d0bbb0e25e44f
source_content_hash: d8134f9449ba56f5130885389b2d741e9802ebff598ab0ca1a7eb3f99e338f6f
generated_at: '2026-12-03T02:37:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d8134f9449ba56f51308
source_anchor: Fine-Tuning Language Models from Human Preferences
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:37:38+00:00'
  source_content_hash: d8134f9449ba56f5130885389b2d741e9802ebff598ab0ca1a7eb3f99e338f6f
  reading_scope: full_text
---

# 从人类偏好微调语言模型：OpenAI 奖励学习技术报告

报告介绍 OpenAI 用人类偏好奖励学习对预训练 GPT-2（774M 参数）进行 RL 微调的方法：先用人类对四个续写的比较训练奖励模型，再用 PPO 优化该奖励，并加 KL 约束防止策略偏离原语言模型。在 BookCorpus 风格续写任务上，仅 5000 次人类比较就使微调模型以 86% 的胜率超过 zero-shot、77% 超过用情感分类器监督微调的基线。在 CNN/Daily Mail 和 TL;DR 摘要任务上用 6 万人类标注训练，模型成为“智能复制器”：几乎全为抽取式，TL;DR 和 CNN/DM 分别有 71% 和 98% 的整句复制，但会跳过无关开头，ROUGE 尚可且人类评估优于监督基线甚至人类参考摘要（96% 和 84%），不过落后于复制前三句的 lead-3 基线。报告还总结在线数据收集的工程与质量控制困难、奖励模型与策略共享参数会过拟合、任务模糊导致标注不一致，以及一次奖励符号反转的 bug 导致模型输出有害内容等教训。

**阅读价值：**了解人类反馈强化学习（RLHF）用于语言模型的早期完整工程实践，包括奖励模型训练、KL 正则、在线/离线数据收集的对比结果与失败教训；其“复制最易保持真实”的发现和摘要可靠性分析对研究生成式摘要的忠实性问题有参考价值。

**证据与限制：**摘要模型本质上是抽取式复制，报告自述可能利用了标注者依赖简单启发式的缺陷，未必反映真实摘要质量；人类标注者之间一致率低（作者与标注者约 38%-44%），数据质量受标注流程影响；结果基于当时实验设置与 Scale AI 标注，作者也指出在线训练的差距可能部分是噪声。

[原文](https://arxiv.org/pdf/1909.08593)

---
article_id: 69e1497843e097065ce7
source_content_hash: a4336c854cffc2bdcbd52c45dd4e43e596c582f9e55536b30ee748d8afeee1e6
generated_at: '2026-12-11T03:18:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a4336c854cffc2bdcbd5
source_anchor: a Mixture-of-Experts (MoE) model comprising over 80 billion parameters
  in total, with 13 billion parameters activated
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:18:37+00:00'
  source_content_hash: a4336c854cffc2bdcbd52c45dd4e43e596c582f9e55536b30ee748d8afeee1e6
  reading_scope: full_text
---

# HunyuanImage 3.0 技术报告：统一多模态理解与生成的开源图像生成模型

报告介绍腾讯混元团队的 HunyuanImage 3.0，一个在自回归框架内统一多模态理解与生成的原生多模态模型，其图像生成模块开源。模型以 Hunyuan-A13B MoE 大语言模型为骨干（总参数超800亿，推理时每token激活约130亿），接入预训练视觉编码器与 VAE，文本token用自回归预测、图像token用扩散建模，并引入广义因果注意力、广义2D RoPE、自动分辨率预测与原生思维链（CoT）训练。数据方面，从超100亿原始图像经三阶段过滤保留近50亿训练图像，配套双语分层描述体系、组合式描述合成及OCR/命名实体代理的双向验证管线。训练分四个渐进阶段（256px至1024px），后训练依次采用 SFT、两阶段 DPO、MixGRPO、SRPO 与自研 ReDA 强化学习方法；并通过扩展 MeanFlow 蒸馏将 NFE 降至4–8步，TMP 剪枝将模型压缩至200亿参数、可部署于单张24GB RTX 4090。评测方面，团队提出基于 LLM/MLLM 的结构化语义对齐指标 SSAE（500条prompt、3500个关键点），GSB 人评显示相对 HunyuanImage 2.1 胜率14.10%，相对 Seedream 4.0、Nano Banana、GPT-Image 分别为1.17%、2.64%、5.00%；另发现 MoE 专家随层级加深呈现模态特化趋势。

**阅读价值：**了解原生多模态图像生成模型的数据清洗与描述管线、混合注意力与位置编码设计、多阶段后训练与蒸馏压缩方案，以及 SSAE 这类基于结构化语义点的评测方法；对构建开源文生图系统或设计多模态评测指标具有工程参考价值。

**证据与限制：**报告为官方自报结果，GSB 胜率基于约1000条prompt、100余名评估者的单次推理对比，SSAE 依赖特定 MLLM 打分，均不等同于普遍性能结论；当时发布版本仅含文生图能力，图生图等编辑任务训练仍在进行中；蒸馏与剪枝后的压缩模型以保持“有竞争力”的质量为目标，非无损压缩。

[原文](https://arxiv.org/pdf/2509.23951)

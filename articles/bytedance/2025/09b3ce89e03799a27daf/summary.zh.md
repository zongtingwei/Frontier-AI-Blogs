---
article_id: 09b3ce89e03799a27daf
source_content_hash: f399bd2cd7c78b29253e7af38ec1dd82f1ab4b0037904cb01d914d6532982f07
generated_at: '2026-12-19T06:55:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f399bd2cd7c78b29253e
source_anchor: BAGEL is a unified, decoder-only model pretrained on trillions of tokens
  curated from large-scale interleaved
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:55:24+00:00'
  source_content_hash: f399bd2cd7c78b29253e7af38ec1dd82f1ab4b0037904cb01d914d6532982f07
  reading_scope: full_text
---

# BAGEL 技术报告：统一多模态理解与生成的开源基础模型及能力涌现分析

报告介绍 BAGEL，一个开源的统一多模态基础模型，总参数14B、激活参数7B，采用 Mixture-of-Transformer-Experts（MoT）架构：理解与生成两组 Transformer 专家通过共享自注意力交互，文本用下一词预测，视觉生成用 Rectified Flow，视觉端分别使用 SigLIP2 ViT 编码器和冻结的 FLUX VAE。模型以 Qwen2.5 LLM 为初始化，在约5.1T以上 token 的交错多模态数据（文本、图文对、视频与网页交错数据及50万条推理增强样本）上按 Alignment、PT（2.5T token）、CT（2.6T token）、SFT（72.7B token）四阶段训练，其中交错数据由视频帧间描述与网页 caption-first 构建流程产出。评测显示：理解基准上超过 Qwen2.5-VL、InternVL2.5 等专用模型；GenEval 得分0.82（加 LLM 重写器0.88），WISE 得分0.52、Self-CoT 后0.70；GEdit-Bench 与 Step1X-Edit 相当，自建的 IntelligentBench 得44.9（Self-CoT 后55.3），显著高于 Step1X-Edit 的14.9。能力涌现分析表明理解、生成、常规编辑和智能编辑分别约在0.18T、0.68T、2.64T、3.61T token 时达到峰值85%，报告还展示了自由图像操控、世界导航与多帧生成等世界建模能力。

**阅读价值：**为统一多模态模型的架构选型（无瓶颈 Integrated Transformer vs 外接扩散模块）、交错数据构建协议（视频帧间描述蒸馏、网页两阶段筛选加 caption-first 插入）、生成/理解数据采样比例与学习率权衡等提供可复用的实践经验；能力涌现曲线可作为判断复杂多模态推理能力何时出现的量化参考；报告开源代码与权重，可直接复现或在其上做后续研究。

**证据与限制：**GenEval、WISE、GEdit-Bench 及 IntelligentBench 的分数主要由 GPT-4.1/GPT-4o 等大模型自动评分，主观性未消除；IntelligentBench 仅350个样例，GPT-4o 只回答其中318题、Gemini 2.0 回答349题，比较不完全对齐；报告自称的“涌现”基于历史 checkpoint 评测曲线，作者承认指标可能产生虚假涌现信号；架构消融仅在1.5B 模型上进行，结论对更大规模的适用性未直接验证；架构对比中 MoE/MoT 仅在生成 MSE 损失上差距明显，CE 差异较小；报告日期为2025年9月2日，属当时快照，后续版本可能有变化。

[原文](https://arxiv.org/pdf/2505.14683)

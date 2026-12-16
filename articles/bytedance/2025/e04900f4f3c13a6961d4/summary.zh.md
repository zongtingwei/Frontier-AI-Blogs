---
article_id: e04900f4f3c13a6961d4
source_content_hash: 0edebe30f0d4c64eb735c3212e143815d1a2f610923cb385a5157a8cd967b525
generated_at: '2026-12-16T04:23:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0edebe30f0d4c64eb735
source_anchor: a native Chinese-English bilingual image generation foundation model
  that excels across diverse dimensions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:50+00:00'
  source_content_hash: 0edebe30f0d4c64eb735c3212e143815d1a2f610923cb385a5157a8cd967b525
  reading_scope: full_text
---

# Seedream 2.0：原生中英双语图像生成基础模型技术报告

报告介绍字节跳动Seed Vision团队的中英双语文生图扩散模型Seedream 2.0。模型采用DiT架构（设计参考SD3的MMDiT原则），以自研decoder-only双语LLM作为文本编码器，结合Glyph对齐的ByT5字符级编码器实现文字渲染，并用Scaled RoPE泛化到未训练分辨率。数据方面构建了包含高质量数据、分布维护数据、中文知识注入数据和主动学习补充数据的预训练体系，配合通用与专用（艺术、文字、超现实）双语caption系统；后训练依次经过CT、SFT、RLHF（三个奖励模型：图文对齐、美学、文字渲染）、Prompt Engineering与Refiner阶段，其中PE使美学提升30%、图文对齐提升5%。评测上，基于Bench-240的ELO总分为中英文中最高；中文文字渲染准确率78%、命中率82%，显著优于MiracleVision 5.0和Kolors 1.5；中国元素基准（350条prompt）上响应率与中国美学评分领先。模型还可适配为指令图像编辑模型SeedEdit，通过多专家数据融合与Face-Aware Loss增强人脸ID保持。

**阅读价值：**适合研究双语（尤其中文）文生图系统的数据管线设计、LLM文本编码器在扩散模型中的微调方法、多奖励模型RLHF流程以及文字渲染与中文文化特征评测基准的构建思路，可作为搭建或评测类似模型的工程参考。

**证据与限制：**性能数据来自团队自建基准（Bench-240、180条prompt的文字渲染基准、350条prompt的中国元素基准）与自报指标（含Internal-Align/Internal-Aes内部模型），对比模型与时间为2024年底至2025年初，结果不代表此后各模型版本表现；自动评测仅覆盖英文prompt；ELO基于约50万次 pairwise 投票，属主观偏好评估；SeedEdit编辑效果基于160张验证集，模型能力描述均为当时官方报告口径。

[原文](https://arxiv.org/pdf/2503.07703)

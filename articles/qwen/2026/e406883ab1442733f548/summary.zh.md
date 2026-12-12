---
article_id: e406883ab1442733f548
source_content_hash: bb053d620030c4dc06635d41f13cb6cd757e2ba08afa79d38ce4ac25a51fc88f
generated_at: '2026-12-11T03:18:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bb053d620030c4dc0663
source_anchor: Qwen3-VL-Embedding-8B attains an overall score of 77.8 on MMEB-V2,
  ranking first among all models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:18:39+00:00'
  source_content_hash: bb053d620030c4dc06635d41f13cb6cd757e2ba08afa79d38ce4ac25a51fc88f
  reading_scope: full_text
---

# Qwen3-VL-Embedding 与 Qwen3-VL-Reranker 多模态检索技术报告

报告介绍 Tongyi Lab 基于 Qwen3-VL 基础模型构建的多模态检索模型系列：Qwen3-VL-Embedding 采用 bi-encoder 架构将文本、图像、视觉文档和视频映射到统一表示空间，Qwen3-VL-Reranker 采用 cross-encoder 对 query-document 对做细粒度相关性判断。训练数据通过 Qwen3-VL-32B 合成图像分类、QA、检索及视频分类、QA、检索、时刻检索等多任务数据（合成数据约3亿），并做正样本精炼与难负例挖掘。训练分三阶段：大规模对比预训练、多任务对比学习与监督微调（同步训练 reranker）、用 reranker 蒸馏加模型合并。模型支持 Matryoshka Representation Learning 灵活调整向量维度、量化感知训练（int8）、最长 32K token 输入，支持30多种语言，提供 2B 与 8B 两种规格。评测中 Qwen3-VL-Embedding-8B 在 MMEB-V2 上得 77.8 分（2026年1月评测），MMTEB 上得 67.9 分；Reranker-8B 较 2B 在多任务上提升约 4.1 分。消融显示 1024 维降到 512 维时文本检索性能仅降约 1.4%，int8 量化几乎无损，二值量化损失明显。

**阅读价值：**可用于了解多模态 embedding/reranker 的数据合成、难负例挖掘、多阶段训练与蒸馏合并的完整流程，以及 MRL 和量化感知训练在实际部署中的精度-存储-延迟权衡，为搭建图文视频统一检索系统提供工程参考。

**证据与限制：**评测分数为报告自报结果（MMEB-V2 领先地位标注为 2026 年 1 月评测时点）；纯文本任务上略低于同规模 Qwen3 Embedding 文本模型；二值量化及低维度下性能下降明显；视觉资源增大呈边际递减且超长上下文有轻微回退；合成训练数据依赖 Qwen3-VL-32B 标注质量。

[原文](https://raw.githubusercontent.com/QwenLM/Qwen3-VL-Embedding/main/assets/qwen3vlembedding_technical_report.pdf)

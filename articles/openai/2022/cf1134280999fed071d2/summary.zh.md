---
article_id: cf1134280999fed071d2
source_content_hash: b0bcf6ae81760c57edf86a1c7225063910239b05e2158f02f86e95775c0fd08e
generated_at: '2026-12-18T01:56:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b0bcf6ae81760c57edf8
source_anchor: we remove and reweight some of these images to change what the model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:56:56+00:00'
  source_content_hash: b0bcf6ae81760c57edf86a1c7225063910239b05e2158f02f86e95775c0fd08e
  reading_scope: full_text
---

# DALL·E 2 预训练缓解措施：数据过滤、去偏与去重

博客介绍 DALL·E 2 的三类预训练缓解措施。其一，用自训分类器（含主动学习）在训练前过滤图形暴力和性内容图像；其二，针对过滤造成的偏见放大（如过滤后 “woman” 关键词频率下降 14% 而 “man” 仅 6%），用基于 CLIP 线性探针的分类器按 P(unfiltered|image)/P(filtered|image) 对样本重新加权，使频率变化降至 1% 和 -1%；其三，发现图像复现源于数据集中大量近似重复（去重移除约四分之一数据），采用多次聚类内的分布式最近邻去重（五个聚类发现 97% 重复对），去重后模型在 50k 提示测试中未再复现训练图像，人工评估还略偏好去重模型。

**阅读价值：**可了解图像生成模型训练数据治理的具体做法：暴力与性内容过滤的分类器训练流程（规格制定、正负样本收集、主动学习、保守阈值偏重召回）、基于关键词频率度量过滤偏见的代理方法、重加权公式，以及利用聚类降低去重计算成本的算法思路，可迁移到类似大规模图文数据集的清洗工作。

**证据与限制：**效果验证主要基于 GLIDE 对比实验、关键词频率代理指标和小规模子集上的重复对发现率，属于当时 OpenAI 的内部自报结果；博客承认过滤器假阳性高（过滤约 5% 数据）、偏见与记忆化问题仍未完全解决，重加权只针对过滤本身引入的偏见，不处理原始数据已有偏见。

[原文](https://openai.com/index/dall-e-2-pre-training-mitigations)

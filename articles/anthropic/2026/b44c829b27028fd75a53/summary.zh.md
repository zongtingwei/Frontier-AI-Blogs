---
article_id: b44c829b27028fd75a53
source_content_hash: 0c059122583f1c73bd0fef464c1f23496dd4ba3de104a2245ce61ab7dab55615
generated_at: '2026-11-16T06:30:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0c059122583f1c73bd0f
source_anchor: optimize more than 30 deep learning models trained for a variety of
  biological tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:30:09+00:00'
  source_content_hash: 0c059122583f1c73bd0fef464c1f23496dd4ba3de104a2245ce61ab7dab55615
  reading_scope: full_text
---

# Claude 加速生物分子建模：优化 30 余个开源模型并降低蛋白质设计成本

博客介绍 Claude 优化了 30 多个用于结构预测、蛋白质设计、蛋白质语言模型和基因组学的深度学习模型，平均加速约 4 倍且输出一致时近 2 倍，并开发 FlashPairformer 内核，在 triangle attention 和 multiplication 上分别比现有标准快 2.7-2.9 倍和 1.7-3.2 倍。其低内存 Big 模式可在单张 NVIDIA GPU 节点上建模超过 10,000 token 的系统。结合这些优化，单个 Claude 模型用约 100 分之一的 GPU 时数（约 150 美元 GPU 与 token 成本）在 16 个靶点上达到此前 de novo 蛋白质结合体设计的相近 in silico ipSAE 分数，相关优化代码已开源。

**阅读价值：**研究者可直接使用开源的优化代码加速 AlphaFold3、OpenFold3、Boltz-2 等模型推理；博客说明的 Big 模式可用于在单节点上预测大型分子机器结构；蛋白质设计竞赛和申请入口信息可供参与者参考。

**证据与限制：**加速与设计结果均为 Anthropic 自报的 in silico 指标（如 ipSAE），其与湿实验结合的预测性是第三方文献结论，本文未包含新湿实验验证；超大系统（31,000-70,000 token）的预测结果并不正确；此前每靶点高达 1 万美元、约 2,500 H100 GPU 时数的资源用量提示结果依赖大量计算。

[原文](https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling)

---
article_id: 2970dbb87b6ccf3061f9
source_content_hash: 7ae368972070f03cbbae5e38dda8af99a64d69258eb16128f0fc922d5781dcb8
generated_at: '2026-12-09T01:06:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7ae368972070f03cbbae
source_anchor: has decreased by a factor of 44x between 2012 and 2019
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T01:06:39+00:00'
  source_content_hash: 7ae368972070f03cbbae5e38dda8af99a64d69258eb16128f0fc922d5781dcb8
  reading_scope: full_text
---

# OpenAI技术报告：衡量神经网络算法效率——训练至AlexNet水平所需算力7年下降44倍

这是OpenAI的Danny Hernandez与Tom Brown发布的技术报告，提出以“达到既有性能所需训练计算量（FLOPs）随时间下降”来量化算法进步。报告主要基于PyTorch示例模型及开源实现，统一用SGD（batch 256、动量0.9、权重衰减1e-4、90 epoch）训练，统计达到79.1% ImageNet top-5准确率（AlexNet水平）所需的总FLOPs。关键结果：2012至2019年所需计算量下降44倍，算法效率约每16个月翻倍，快于同期摩尔定律的11倍；ResNet-50水平为10倍（约17个月翻倍）。报告还将效率提升分解为epoch减少与每epoch FLOPs降低，如EfficientNet-b0分别贡献22倍和2.0倍。其他领域：WMT-14翻译上Transformer较Seq2Seq省61倍、较GNMT省9倍，Go为8倍、Dota为5倍（后两者时间短、来自单一团队，属不同机制）。报告推断推理效率提升速率与训练相近，并估计2012-2018年最大AI实验的“有效训练算力”增长750万倍（AI and Compute的30万倍乘以算法效率约25倍），并承认该估算较思辨性。报告将44倍提升主要归因于稀疏性、批归一化、残差连接、架构搜索与适当缩放，但未做系统消融。

**阅读价值：**适合用于理解如何以固定性能下的训练FLOPs作为算法进步的可量化指标，为比较不同架构效率、分解数据效率与单步计算效率提供具体方法和数据表（附录含各模型teraflop/s-days与准确率对照）；对研究AI进展测量、撰写相关政策或投资分析的人可提供基准数字与方法论。

**证据与限制：**数据点少且集中于图像分类、机器翻译与游戏等获得大量投资、公认进展大的任务，能否推广到其他AI任务是开放问题；报告自述方法可能低估算法进步，因为首次实现新能力（如AlexNet、AlphaGo）的突破未被计入；分析只算最终训练运行的FLOPs，未涵盖总研发成本、低精度计算与GPU利用率提升；结果对所选性能水平敏感——若AlexNet只训练62 epoch，总提升会算成30倍而非44倍；Go与Dota的数据来自短周期、单一团队，与长期社区趋势不同机制；7.5百万倍有效算力估计部分依赖AI and Compute趋势，报告称其为较思辨的推算。

[原文](https://arxiv.org/pdf/2005.04305)

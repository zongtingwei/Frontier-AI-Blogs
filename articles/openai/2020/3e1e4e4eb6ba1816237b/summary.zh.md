---
article_id: 3e1e4e4eb6ba1816237b
source_content_hash: 942c69ab979ec2936017a8871dd613e98384a318f5ea30cb185f097eab027d4c
generated_at: '2026-12-18T01:57:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 942c69ab979ec2936017
source_anchor: the amount of compute needed to train a neural net to the same performance
  on ImageNet
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:09+00:00'
  source_content_hash: 942c69ab979ec2936017a8871dd613e98384a318f5ea30cb185f097eab027d4c
  reading_scope: full_text
---

# AI 与效率：算法效率提升趋势分析

OpenAI 发布的分析显示，自2012年以来，在 ImageNet 分类上达到同等性能所需的训练算力每16个月下降一半；相比2012年，达到 AlexNet 水平所需算力减少44倍，同期 Moore 定律仅能带来11倍改进。分析主要基于开源复现实现，ResNet-50 水平上观测到17个月的倍减周期；在翻译、围棋和 Dota 2 等任务上，较短时间尺度内效率提升更快，如 Transformer 比 seq2seq 少用61倍算力达到 WMT'14 英法翻译同等性能。官方提出算法效率与硬件效率增益是相乘关系，并宣布开始公开追踪 ImageNet 和 WMT14 的效率 SOTA。

**阅读价值：**可用于估算在高度投入的 AI 任务中算法进步相对硬件进步的贡献幅度，为训练成本预测、研究资源规划和 AI 政策中的算力测量讨论提供量化参考。

**证据与限制：**原文指出数据点仅来自少数任务，趋势对其他 AI 任务的普适性不明；分析只关注优化模型的最终训练运行成本而非总开发成本，也未量化首次实现新能力所需的算法突破；文中明确不对趋势能否外推作猜测。相关预测属于官方估算与分析，非实验验证结果。

[原文](https://openai.com/index/ai-and-efficiency)

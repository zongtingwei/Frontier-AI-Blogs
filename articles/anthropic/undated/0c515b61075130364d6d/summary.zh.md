---
article_id: 0c515b61075130364d6d
source_content_hash: 80008872dc14e33ee39f2ab85f7d42fbf2f7b877b9d8dc79ee0faf9c21cdc74f
generated_at: '2026-11-13T08:15:14+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: bac04a98302208
source_anchor: Our method is centered on “QK attributions,” which describe attention
  head scores as a bilinear function
validation: schema, Chinese text, exact source anchor, source version
---

# 通过特征交互追踪注意力计算

文章提出 QK 归因，将 softmax 前的注意力分数分解为查询端与键端特征的双线性交互，并用各注意力头对图边的贡献补充归因图，解释信息为何被关注及如何传递。研究在 Claude 3.5 Haiku 的归纳续写、反义词、选择题和陈述判断案例中分析相关机制，借助定向干预验证部分解释，并发现任务机制与通用启发式并行参与计算。

**阅读价值：**为机制可解释性研究提供分析路径：先定位承载特征影响的注意力头，再检查 QK 特征交互并实施干预，可作为研究实体绑定、状态追踪和上下文学习的参考。

**证据与限制：**结果来自初步案例，不能据此认定注意力头在所有提示中执行相同算法。方法直接解释注意力分数，尚不能自动筛出跨位置竞争中的关键抑制项；当前图构建方式还存在 MLP 归因局部性、重构误差及长上下文计算成本问题。

[原文](https://transformer-circuits.pub/2025/attention-qk/index.html)

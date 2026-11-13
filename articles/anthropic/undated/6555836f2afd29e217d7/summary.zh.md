---
article_id: 6555836f2afd29e217d7
source_content_hash: 7a3ebb88327cf0470911e2e8b421f0e1b42305e32c5875c659fe8ad7657bd970
generated_at: '2026-11-13T08:09:46+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 166abda55496cc
source_anchor: The base64 feature has overlap between its "real weights" and "interference
  weights".
validation: schema, Chinese text, exact source anchor, source version
---

# 干扰权重的玩具模型研究

这份初步研究用玩具模型探索权重叠加产生的干扰权重，说明即使找到了正确特征，特征间的有效连接仍可能混入不改善损失的成分。作者比较相对理想权重的偏差、单权重消融的损失贡献等定义，并测试幅度、归因和作用频率等低成本启发式指标；实验还显示真实权重与干扰权重可以重叠，简单删除小权重并不足够。

**阅读价值：**为从单样本归因图走向全局电路分析提供问题框架，可参考其玩具模型、消融定义和启发式筛选方法设计后续研究。

**证据与限制：**作者明确要求低置信度解读，主要证据来自玩具模型，部分未训练至收敛；不同定义并不等价，全模型精确计算难以扩展，干扰权重对对齐是否可忽略仍属假说。

[原文](https://transformer-circuits.pub/2025/interference-weights/index.html)

---
article_id: d70db304a551de6d99a6
source_content_hash: 6bf5e853167a880ed573951e433c01e0e32b5adf7ac5490ac5d6676d4a92b716
generated_at: '2026-11-16T11:05:02+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6bf5e853167a880ed573
source_anchor: we propose DM21, a neural network achieving state of the art accuracy
  on large parts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:02+00:00'
  source_content_hash: 6bf5e853167a880ed573951e433c01e0e32b5adf7ac5490ac5d6676d4a92b716
  reading_scope: full_text
---

# 用AI在量子尺度模拟物质：DM21改进密度泛函理论

博客介绍DeepMind发表于Science的DM21，一种以神经网络表示密度泛函（DFT核心映射）的方法。通过在训练数据中纳入分数电子行为等精确数学性质，DM21解决了传统泛函的离域化误差和自旋对称性破缺两个长期问题，并在大规模化学基准上达到当时最先进的精度，代码已开源。

**阅读价值：**理解DM21如何以数据驱动方式构建密度泛函近似，可用于化学模拟研究中参考其思路与开源代码。

**证据与限制：**精度结论基于论文发表时的基准评测；DFT本身仍是近似方法，博客未给出电池、太阳能电池等复杂应用的实际验证结果。

[原文](https://deepmind.google/blog/simulating-matter-on-the-quantum-scale-with-ai)

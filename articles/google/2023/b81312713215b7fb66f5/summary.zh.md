---
article_id: b81312713215b7fb66f5
source_content_hash: bbb8e23d922a516a6b4c6b0342e43ce683cedc4a93e11f4a83a365565c7935fc
generated_at: '2026-11-16T11:05:39+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: bbb8e23d922a516a6b4c
source_anchor: Of its 2.2 million predictions, 380,000 are the most stable, making
  them promising candidates for experimental synthesis.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:38+00:00'
  source_content_hash: bbb8e23d922a516a6b4c6b0342e43ce683cedc4a93e11f4a83a365565c7935fc
  reading_scope: full_text
---

# GNoME深度学习工具发现220万种新晶体材料

博客介绍发表于Nature的GNoME（Graph Networks for Materials Exploration）图神经网络工具，通过结构管线与成分管线两条路径生成候选晶体，结合密度泛函理论（DFT）计算与主动学习迭代，预测出220万种新晶体，其中38万种位于新设定"最终凸包"上的最稳定材料。官方称材料稳定性预测发现率从约50%提升至80%（基于MatBench Discovery基准），并指出外部实验室已独立合成其中736种。

**阅读价值：**了解AI规模化预测无机晶体稳定性的方法（图神经网络+主动学习+DFT验证）、38万种稳定材料数据已向Materials Project开放，可用于材料研究选题。

**证据与限制：**38万种稳定材料为计算预测，其中仅736种被外部团队独立实验合成；Berkeley Lab A-Lab自主实验合成超过41种新材料为合作团队报告的结果，实际可合成与应用仍需进一步实验验证。

[原文](https://deepmind.google/blog/millions-of-new-materials-discovered-with-deep-learning)

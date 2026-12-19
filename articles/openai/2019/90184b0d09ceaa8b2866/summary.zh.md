---
article_id: 90184b0d09ceaa8b2866
source_content_hash: 1316ec303e1635887f29c86eebc4729528aef462c3a7d34096202e2e19524b66
generated_at: '2026-12-19T06:33:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1316ec303e1635887f29
source_anchor: robustness against one type of distortion
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:26+00:00'
  source_content_hash: 1316ec303e1635887f29c86eebc4729528aef462c3a7d34096202e2e19524b66
  reading_scope: full_text
---

# UAR指标：评估神经网络对未见对抗攻击的鲁棒性

博客介绍OpenAI提出的三步评估方法：对模型测试与训练不相似的多种失真类型（如L1、L2-JPEG、Elastic、Fog）、使用经强模型校准的宽范围失真大小，并以对抗训练模型为基准计算UAR分数。结果显示，对抗某一已知失真的鲁棒性通常无法迁移到未见失真，甚至可能降低对未见失真的鲁棒性。

**阅读价值：**可用于设计对抗鲁棒性评测方案：避免只测L∞或L2失真，参考其代码包中提供的多种攻击实现、预训练模型和校准失真大小，用UAR分数比较模型与知晓攻击类型的强防御的差距。

**证据与限制：**结论基于图像分类器与所列失真类型的实验；UAR接近100仅表示与知晓该攻击的对抗训练防御相当，是较高难度的目标，博客未给出达到此水平的模型结果。

[原文](https://openai.com/index/testing-robustness)

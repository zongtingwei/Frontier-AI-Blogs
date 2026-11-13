---
article_id: 0ea53cd481f01fe279b8
source_content_hash: 27c651664fef76f19cdcc4c1df93202c14a680548cae45ab7f0d31d02c3bf328
generated_at: '2026-11-13T08:37:00+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b06c17c4dbc6a7
source_anchor: we can create a single perturbed image that is simultaneously adversarial
  at all desired scales.
validation: schema, Chinese text, exact source anchor, source version
---

# 对图像变换具有鲁棒性的对抗输入

文章展示了在多种缩放和视角条件下仍能误导分类器的对抗图像，并以猫被 Inception v3 误判为电脑的示例说明普通扰动可能因轻微缩放失效。研究将优化目标扩展到随机变换输入的分类器集合，使同一扰动在多种尺度下保持攻击效果。进一步加入旋转、平移、噪声和均值偏移后，官方报告该示例在测试时随机抽取的这些变换下仍具有对抗性。

**阅读价值：**为视觉模型安全评测提供参考：应测试经过针对性优化、能跨输入变换保持效果的扰动，而非只检验单一视角攻击。

**证据与限制：**文中主要展示图像分类示例及设定变换分布内的测试，未验证真实自动驾驶系统或所有物理环境中的攻击效果。

[原文](https://openai.com/index/robust-adversarial-inputs)

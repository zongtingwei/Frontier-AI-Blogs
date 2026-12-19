---
article_id: 0ea53cd481f01fe279b8
source_content_hash: 07f29fa2c2232aeec29805797d25e4827de238d47f3a677ee1f7e720727b0993
generated_at: '2026-12-19T06:33:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 07f29fa2c2232aeec298
source_anchor: By adding random rotations, translations, scales, noise, and mean shifts
  to our training perturbations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:44+00:00'
  source_content_hash: 07f29fa2c2232aeec29805797d25e4827de238d47f3a677ee1f7e720727b0993
  reading_scope: full_text
---

# 鲁棒对抗样本：在缩放与变换下仍能欺骗图像分类器

OpenAI 用投影梯度下降方法，针对随机缩放输入的分类器集成进行优化，生成尺度不变的对抗样本；即使只修改猫对应区域的像素，也能在多个尺度下让 Inception v3 将猫图误判为台式电脑。再加入随机旋转、平移、缩放、噪声和均值偏移，可生成对整类变换分布都不变的单一对抗样本。实验还发现，仅 1.002 倍的缩放就会让对抗标签失效，说明普通对抗样本在图像变换下很脆弱。

**阅读价值：**展示了一种生成对缩放等图像变换具有鲁棒性的对抗样本的具体优化技术，可用于评估图像分类模型在多视角、多尺度输入下的安全性，并反驳“自驾驶汽车因多角度采集而难以被恶意欺骗”的说法。

**证据与限制：**实验基于 ImageNet 上训练的 Inception v3 分类器，为数字图像层面研究；博客未涉及自动驾驶系统的实际安全验证。

[原文](https://openai.com/index/robust-adversarial-inputs)

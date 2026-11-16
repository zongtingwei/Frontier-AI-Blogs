---
article_id: 1f0d6e2b939d606b7f11
source_content_hash: 00bcb9cde2c9abf2666593d5854a945d3b262680ee95fa16365c11fd228b78d2
generated_at: '2026-11-16T11:13:29+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 00bcb9cde2c9abf26665
source_anchor: Style transfer apps use deep neural networks (a technique in machine
  learning) to look at images
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:13:29+00:00'
  source_content_hash: 00bcb9cde2c9abf2666593d5854a945d3b262680ee95fa16365c11fd228b78d2
  reading_scope: full_text
---

# 风格迁移如何将照片变成艺术图像

博客解释所谓“艺术滤镜”实际采用风格迁移，而非普通滤镜：应用通过深度神经网络区分一张图像的内容与另一张图像的风格，再合成兼具两者的新图像。Google 一个团队当时还在研究把多种风格合并到单次迁移中并实时完成，技术细节链接至 Research Blog；文中视频演示把作者的狗照片转成类似 Kandinsky 的艺术作品。

**阅读价值：**可用于快速理解风格迁移的内容、风格分离与合成思路，以及多风格实时迁移这一研究方向，并找到原研究博客入口。

**证据与限制：**这是面向普通读者的概念介绍，没有算法公式、实验设置或质量与速度指标，也未证明所有应用均采用同一实现。

[原文](https://blog.google/innovation-and-ai/products/machine-learning-turns-photos-works-art)

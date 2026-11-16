---
article_id: b9fb927a6e80930b2870
source_content_hash: e4943dd68b8f2804726f3440d545887490a03c5d5d980b14920b3174f0a689ba
generated_at: '2026-11-16T11:05:41+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: e4943dd68b8f2804726f
source_anchor: our networks have a strong bias towards object shape rather than colour
  or texture
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:41+00:00'
  source_content_hash: e4943dd68b8f2804726f3440d545887490a03c5d5d980b14920b3174f0a689ba
  reading_scope: full_text
---

# 用认知心理学解释深度神经网络：形状偏好案例研究

博客介绍DeepMind被ICML接收的论文，用认知心理学实验方法研究深度网络的“黑箱”问题。案例测量了Matching Networks和Inception基线在one-shot词学习任务中的“形状偏好”：像人类儿童一样，这些网络显著倾向于依据物体形状而非颜色或纹理做标签匹配。研究还发现形状偏好随训练逐渐出现，且不同随机种子训练的网络偏好水平不同，表现相同的网络可能依赖不同归纳偏置。

**阅读价值：**示范了如何借用认知心理学的经典实验范式（如形状偏好测量）来探测神经网络内部的归纳偏置，为可解释性研究提供可复用的行为测评思路。

**证据与限制：**结论基于图像分类任务和特定网络架构；博客强调结论需基于大量训练模型的样本，且形状偏好的存在与one-shot学习性能之间无因果关系证明。

[原文](https://deepmind.google/blog/interpreting-deep-neural-networks-using-cognitive-psychology)

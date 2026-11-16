---
article_id: 7035add96d424027508f
source_content_hash: 9082a480ecca9c5398b8629182dec8d805b9465b0fb4bcd14723b4d946105aea
generated_at: '2026-11-16T11:21:13+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9082a480ecca9c5398b8
source_anchor: They allow researchers to explore quantum algorithms under idealized
  conditions and are more readily available.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:12+00:00'
  source_content_hash: 9082a480ecca9c5398b8629182dec8d805b9465b0fb4bcd14723b4d946105aea
  reading_scope: full_text
---

# qsim：用于开发与测试量子算法的开源模拟器

博客介绍开源量子模拟器 qsim，帮助研究者在理想条件下编写、调试量子算法，并为真实硬件实验做准备；官方称当时可在笔记本上模拟约30个量子比特，在 Google Cloud 上模拟最多40个。Google 将其用于算法与处理器测试，并结合 Cirq、TensorFlow Quantum 训练涉及数十万条电路的量子机器学习模型；已有 Cirq 算法可在 Colab 中修改一行代码接入。

**阅读价值：**可作为量子电路开发、调试和基准测试的工具参考，也说明了 qsim 与 Cirq、TensorFlow Quantum 等工具的协作方式。

**证据与限制：**这里描述的是经典计算机上的量子模拟，不是新增真实量子硬件能力。模拟规模与加速效果属于当时官方表述，文章未给出具体硬件配置、运行时间或完整基准；理想条件模拟不能直接证明含噪硬件上的表现。

[原文](https://blog.google/innovation-and-ai/products/qsim-explore-quantum-algorithms)

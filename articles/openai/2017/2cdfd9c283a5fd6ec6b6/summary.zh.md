---
article_id: 2cdfd9c283a5fd6ec6b6
source_content_hash: b6e4fb4c106c8826c21fc649b4f4207adc99d4c6fa435841d1c8beefb5c0facd
generated_at: '2026-12-19T06:33:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b6e4fb4c106c8826c21f
source_anchor: trained entirely in simulation and deployed on a physical robot
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:41+00:00'
  source_content_hash: b6e4fb4c106c8826c21fc649b4f4207adc99d4c6fa435841d1c8beefb5c0facd
  reading_scope: full_text
---

# OpenAI 机器人单次演示模仿学习系统介绍

博客介绍一个完全在仿真中训练、部署到真实机械臂上的机器人系统。系统由视觉网络和模仿网络组成：视觉网络用域随机化的仿真图像训练，从不使用真实图像；模仿网络基于 one-shot imitation learning 算法，在 VR 中观看人类单次演示后，能从任意初始状态完成同一任务。该方法在方块堆叠任务上验证，训练数据由仿真中的脚本策略生成，并通过向脚本策略注入噪声使策略学会从失误中恢复。

**阅读价值：**可用于了解 one-shot imitation learning 与域随机化的实际部署流程，以及通过演示对（同任务不同初始状态）的监督学习实现任务意图推断和泛化的训练设计。

**证据与限制：**博客展示的验证限于仿真中可用脚本策略生成的方块堆叠任务；当时演示主要为堆叠方块，模仿网络需在每任务数千个演示、数十个任务上训练才能泛化，未涉及其他真实任务的性能数据。

[原文](https://openai.com/index/robots-that-learn)

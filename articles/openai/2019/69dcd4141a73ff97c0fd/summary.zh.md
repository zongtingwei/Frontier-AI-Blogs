---
article_id: 69dcd4141a73ff97c0fd
source_content_hash: 15c11ab96e61390d21611cedf32ef6266fc495c726f7948d9bc05074828cf809
generated_at: '2026-12-19T06:33:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 15c11ab96e61390d2161
source_anchor: endlessly generates progressively more difficult environments in simulation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:27+00:00'
  source_content_hash: 15c11ab96e61390d21611cedf32ef6266fc495c726f7948d9bc05074828cf809
  reading_scope: full_text
---

# OpenAI用机器手复原魔方：仿真训练与自动域随机化（ADR）

博客介绍OpenAI自2017年5月起训练类人机器手复原魔方，神经网络完全在仿真中用强化学习训练，结合Kociemba算法选择解法步骤，并提出Automatic Domain Randomization（ADR）：随网络性能提升自动扩大域随机化范围，实现仿真到真实机器人的迁移。当时系统复原魔方的成功率为60%（需15次旋转的较简单打乱），最困难的26次旋转打乱下仅20%；系统在未训练过的扰动（如被长颈鹿玩偶戳、重置记忆、破坏关节）下仍能完成多数翻转和面旋转，但非峰值表现。作者还通过记忆可视化观察到涌现式元学习现象，并测试了从Locked cube到普通魔方的多款原型。

**阅读价值：**了解ADR的具体训练流程（从单一非随机环境起步、按性能阈值逐步增加随机化）、域随机化与手动随机化在方块翻转任务上的对比结果，以及仿真到真实迁移的实验设计与局限，可用于研究机器人操控和sim-to-real方法。

**证据与限制：**成功率为博客当时的官方报告数据，且对最困难打乱成功率仅20%；失败概率、元学习等实验均在仿真中1万次试验测得，结论基于官方论文arXiv:1910.07113；硬件为已有15年历史的机器手，不涉及通用机器人之外的推广效果。

[原文](https://openai.com/index/solving-rubiks-cube)

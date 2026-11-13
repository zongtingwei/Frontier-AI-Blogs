---
article_id: 2d6c85bd3e8673cf6c78
source_content_hash: ab2b0fdf28b39feefc15869ab940284e529437d39ef6ce60fb6a7a3a935d94bf
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: The simulator need not match the real-world in appearance or dynamics
validation: schema, Chinese text, exact source anchor, source version
---

# 从仿真泛化到现实

文章介绍将完全在仿真中训练的机器人控制器部署到实体机器人，使其通过闭环反馈应对简单任务中的环境变化。动力学随机化覆盖质量、摩擦、延迟和噪声等 95 项属性，配合 LSTM 完成推冰球；另一方案结合 HER、视觉域随机化和非对称 actor-critic，实现基于图像的控制。官方同时报告，动力学随机化使训练约慢三倍，图像输入训练比状态输入约慢五至十倍。

**阅读价值：**可参考其应对仿真与现实差异、稀疏奖励和部分可观测性的组合方法，并将额外训练成本纳入实验规划。

**证据与限制：**证据限于文中简单机器人任务；通用机器人是研究方向，少量现实自校准的路线也不等于已完成通用能力验证。

[原文](https://openai.com/index/generalizing-from-simulation)

---
article_id: 96322b294d065cf6a4d9
source_content_hash: 109c594e1e7e49b0e6c0b72171d94de4612e551058544c95de3223c9317bcc70
generated_at: '2026-12-18T01:57:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 109c594e1e7e49b0e6c0
source_anchor: adding adaptive noise to the parameters of reinforcement learning algorithms
  frequently boosts performance
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:29+00:00'
  source_content_hash: 109c594e1e7e49b0e6c0b72171d94de4612e551058544c95de3223c9317bcc70
  reading_scope: full_text
---

# 参数噪声用于强化学习探索

博客介绍在强化学习智能体的神经网络策略参数中加入自适应噪声，而非传统 action space 噪声，使探索在不同时间步保持一致。在 HalfCheetah 环境训练20个 episode 后策略得分约3,000，传统 action noise 仅约1,500。实现上用 layer normalization 解决各层扰动敏感度差异，并通过测量扰动对 action space 的影响自适应调整噪声规模；同时发布了集成该技术的 DQN、DDPG 等基线代码及 Atari 和 Mujoco 基准。

**阅读价值：**帮助理解参数空间噪声与 action space 噪声的区别及适用场景；对实现强化学习探索机制的读者，可参考其自适应噪声调节方案和开源基线代码进行实验。

**证据与限制：**结果为 OpenAI 在 Gym、Atari 子集和 Mujoco 仿真任务上的报告，属研究性实验结果；博客介绍当时的方法，未涉及真实世界应用效果。

[原文](https://openai.com/index/better-exploration-with-parameter-noise)

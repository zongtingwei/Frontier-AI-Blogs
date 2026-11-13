---
article_id: 6b89bea3012e9afe8184
source_content_hash: 741e79e343833455d173ddaf47ac207e96d6de288678aec5be7648a7179be6fd
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: By training on pairs we’re able to create policies that quickly adapt
  to previously unseen environments
validation: schema, Chinese text, exact source anchor, source version
---

# 用于机器人摔跤的元学习

文章将 MAML 的优化目标从单个环境扩展为环境对，使策略能够利用新环境中少量交互获得的奖励，通过参数更新持续适应。研究在四足、六足和八足模拟机器人多轮摔跤中比较固定策略与可适应策略，报告后者能迅速击败更强的非元学习对手，也能适应部分肢体功能丧失。当时还发布了实验使用的 MuJoCo 环境与训练策略。

**阅读价值：**为多智能体对抗中的在线适应、以及机器人自身状态变化后的策略调整提供研究参考。

**证据与限制：**结果来自仿真摔跤和模拟身体故障；文章要求新环境不能过度偏离既有环境，未证明实体机器人或任意分布变化下的适应能力。

[原文](https://openai.com/index/meta-learning-for-wrestling)

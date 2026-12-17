---
article_id: 77b84641aca1f367845d
source_content_hash: a57f8e1a6fdd05c349a74490efe6d5bc8edbbcf8ee74268951a0ec2f72da3f77
generated_at: '2026-12-17T05:37:25+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: a57f8e1a6fdd05c349a7
source_anchor: 团队通过该成果发现，简单的 BFS 方法经过系统优化后，可在大规模定理证明任务中展现卓越性能与效率，无需复杂的蒙特卡洛树搜索和价值函数。
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:24+00:00'
  source_content_hash: a57f8e1a6fdd05c349a74490efe6d5bc8edbbcf8ee74268951a0ec2f72da3f77
  reading_scope: full_text
---

# BFS-Prover：以最优先树搜索提升形式化定理证明

博客介绍豆包大模型团队的 BFS-Prover，将大语言模型与最优先树搜索结合，通过专家迭代和自适应数据过滤、利用 Lean4 编译器负反馈进行直接偏好优化，以及长度归一化来兼顾深层路径探索。官方报告称，其在 MiniF2F 固定计算量评估中取得 70.83% 准确率，累积评估达到 72.95%，并证明了其中多道 IMO 题目；论文与模型当时已公开。

**阅读价值：**可用于研究如何以较简洁的搜索架构替代蒙特卡洛树搜索和价值函数，并为专家迭代、负反馈训练及长链证明搜索提供具体设计与基准对照。

**证据与限制：**结果来自团队在 MiniF2F 上的模型评测，不能据此推断其在其他数学领域、本科或研究生级定理上的表现；IMO 示例也属于形式化基准中的证明结果，不代表开放数学研究能力。

[原文](https://seed.bytedance.com/zh/blog/seed-research-%E5%BD%A2%E5%BC%8F%E5%8C%96%E6%95%B0%E5%AD%A6%E6%8E%A8%E7%90%86%E6%96%B0-sota-bfs-prover-%E6%A8%A1%E5%9E%8B%E6%9C%80%E6%96%B0%E5%BC%80%E6%BA%90)

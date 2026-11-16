---
article_id: 9b3106bb3d0b94876c6d
source_content_hash: 7fe66487eba8166ea0da9fc17ec00b78380ca809c95316305efc5534265676c2
generated_at: '2026-11-16T08:44:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7fe66487eba8166ea0da
source_anchor: BFS-Prover achieved a 72.95% accuracy on the benchmark MiniF2F test
  set
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:44:14+00:00'
  source_content_hash: 7fe66487eba8166ea0da9fc17ec00b78380ca809c95316305efc5534265676c2
  reading_scope: full_text
---

# BFS-Prover：基于最优优先搜索的形式化定理证明开源模型

字节跳动豆包（Seed）团队介绍 BFS-Prover，一个结合大语言模型与最优优先树搜索（BFS）的自动形式化定理证明系统。系统采用三项技术：带自适应数据过滤的专家迭代、基于 Lean4 编译器反馈的直接偏好优化（DPO），以及 BFS 中的长度归一化评分。在 MiniF2F 测试集上，固定预算（2048×2×600 次推理调用）下达到 70.83% 准确率，累计评测达 72.95%，超过基于 MCTS 或价值函数的 InternLM2.5-StepProver、HunyuanProver 和 DeepSeek-Prover-V1.5，并证明了多个 IMO 题目。论文已公开，模型当时已在 HuggingFace 开源。

**阅读价值：**可用于了解无需 MCTS 和价值函数的定理证明系统设计思路，包括数据过滤、负反馈 DPO 和长度归一化的具体做法；文中给出论文（arXiv:2502.03438）和模型开源链接，便于复现或在此基础上做形式化数学推理研究。

**证据与限制：**结果基于博客自报的 MiniF2F 测试集评测，为竞赛级数学题形式化证明，不涉及更高等难度定理的验证；团队计划扩展到本科及研究生级定理但当时尚未有结果；不同方法的准确率对比依赖各自的计算预算设置。

[原文](https://seed.bytedance.com/en/blog/seed-research-new-sota-in-formal-mathematical-reasoning-bfs-prover-model-now-open-sourced)

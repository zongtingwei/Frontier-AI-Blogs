---
article_id: 9b3106bb3d0b94876c6d
source_content_hash: e3e33cbcc493fb568be3d7417c508060753d92623b794407ab042d7eaacaa27b
generated_at: '2026-12-16T12:54:18+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: e3e33cbcc493fb568be3
source_anchor: The team found that the simple BFS method, after systematic optimization,
  can deliver superior performance and efficiency
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:18+00:00'
  source_content_hash: e3e33cbcc493fb568be3d7417c508060753d92623b794407ab042d7eaacaa27b
  reading_scope: full_text
---

# BFS-Prover 简化搜索实现形式化证明新结果

BFS-Prover 将 LLM 与最优先树搜索结合，通过专家迭代和自适应过滤、利用 Lean4 错误反馈的 DPO、长度归一化，避免依赖 MCTS 或价值函数，并以 LeanDojo 形成数据—训练—搜索闭环。固定预算下 MiniF2F 准确率 70.83%，累积评估达 72.95%，超过文中对比系统；还证明了测试集内五道 IMO 题，模型与论文当时已公开。

**阅读价值：**为自动定理证明提供较简洁的搜索基线，展示如何将编译器负反馈转为偏好数据，并用路径评分平衡高概率利用与深层探索。

**证据与限制：**结果限于 MiniF2F、指定搜索预算及累积评估协议，不能外推到本科、研究生或开放数学问题；SOTA 为团队相对文中所列系统的报告，并非普遍数学能力证明。

[原文](https://seed.bytedance.com/en/blog/seed-research-new-sota-in-formal-mathematical-reasoning-bfs-prover-model-now-open-sourced)

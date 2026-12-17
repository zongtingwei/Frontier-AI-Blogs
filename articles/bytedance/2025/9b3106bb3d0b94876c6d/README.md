# BFS-Prover 简化搜索实现形式化证明新结果

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-02-25

BFS-Prover 将 LLM 与最优先树搜索结合，通过专家迭代和自适应过滤、利用 Lean4 错误反馈的 DPO、长度归一化，避免依赖 MCTS 或价值函数，并以 LeanDojo 形成数据—训练—搜索闭环。固定预算下 MiniF2F 准确率 70.83%，累积评估达 72.95%，超过文中对比系统；还证明了测试集内五道 IMO 题，模型与论文当时已公开。

### 用途

为自动定理证明提供较简洁的搜索基线，展示如何将编译器负反馈转为偏好数据，并用路径评分平衡高概率利用与深层探索。

### 证据与限制

结果限于 MiniF2F、指定搜索预算及累积评估协议，不能外推到本科、研究生或开放数学问题；SOTA 为团队相对文中所列系统的报告，并非普遍数学能力证明。

[原文](https://seed.bytedance.com/en/blog/seed-research-new-sota-in-formal-mathematical-reasoning-bfs-prover-model-now-open-sourced)

# BFS-Prover：豆包大模型团队开源形式化数学定理证明系统，MiniF2F 达 72.95%

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-02-25

豆包大模型团队提出 BFS-Prover，将 LLM 与最优先树搜索（BFS）结合用于 Lean4 自动形式化定理证明，采用专家迭代与自适应数据过滤、基于 Lean4 编译器反馈的 DPO、长度归一化评分三项技术。在 MiniF2F 测试集上，固定计算量（2048×2×600 次推理调用）下达 70.83%，累积评估达 72.95%，超过 InternLM2.5-StepProver、HunyuanProver、DeepSeek-Prover-V1.5 等系统，并证明多个 IMO 题目。论文与模型已开源。

### 用途

了解无需 MCTS 与价值函数的简洁定理证明路线设计；论文与 HuggingFace 模型可用于复现或改进形式化证明系统。

### 证据与限制

结果为官方报告，限于 MiniF2F 基准与指定计算预算；团队称本科及研究生级别定理证明能力仍待提升。

[原文](https://seed.bytedance.com/zh/blog/seed-research-%E5%BD%A2%E5%BC%8F%E5%8C%96%E6%95%B0%E5%AD%A6%E6%8E%A8%E7%90%86%E6%96%B0-sota-bfs-prover-%E6%A8%A1%E5%9E%8B%E6%9C%80%E6%96%B0%E5%BC%80%E6%BA%90)

# Seed Prover 1.5：通过新型智能体架构提升形式化数学推理

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-24

字节跳动 Seed 团队发布形式化数学推理专用模型 Seed Prover 1.5，通过大规模 Agentic RL 训练，模型可将自然语言证明转化为 Lean 引理草图，并由智能体 Prover 并行调用 Mathlib 检索、Python 执行和增量引理验证等工具完成形式化证明。博客报告该模型在 16.5 小时内完成 2025 年 IMO 前五题的可编译 Lean 证明，按既往 IMO 评分标准得 35/42，达到金牌线；RL 训练集证明成功率从约 50% 升至近 90%。

### 用途

了解用 Lean 编译器的客观反馈作为 RL 奖励信号、结合三重信号（编译器校验、自然语言 Prover 审查、Rubric 评分）训练草图模型的具体做法，可作为构建工具调用型形式化推理系统的参考；博客附有技术报告（arXiv:2512.17260）与 Putnam 2025 的 Lean 证明代码链接。

### 证据与限制

性能数据为厂商自报结果，未含第三方复现；35/42 为按既往 IMO 评分标准折算，非官方评审成绩；pass@8*8 设置下计算成本约 0.4 GPU 天/题；未来展望部分仅为方向设想。

[原文](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)

# UltraMem超稀疏架构降低MoE推理成本

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-02-12

ByteDance Doubao团队介绍UltraMem，一种结合PKM稀疏记忆设计并改进架构、值检索和隐式参数扩展的超稀疏模型。博客称在相同参数和激活条件下，UltraMem相较MoE推理速度提升2至6倍、推理成本最高降低83%，并在部分规模的模型性能上优于MoE；论文已被ICLR 2025接收。

### 用途

可作为低延迟推理、代码补全和稀疏模型扩展的架构参考，重点关注多层记忆、TDQKR检索和Implicit Value Expansion。

### 证据与限制

结果来自博客所述实验规模和比较设置，性能与速度不能直接外推到所有批大小、硬件或任务；文章也承认超大批量场景及参数优化、激活策略仍需研究。

[原文](https://seed.bytedance.com/en/blog/seed-research-new-ultra-sparse-architecture-reduces-inference-costs-by-up-to-83-compared-to-moe)

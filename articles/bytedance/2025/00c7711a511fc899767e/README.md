# UltraMem：降低显存访问开销的超稀疏模型架构

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-02-12

博客介绍字节跳动豆包团队的 UltraMem：借鉴 PKM，将单层大记忆层拆为分布式的多个小记忆层并加入跨层连接，采用 TDQKR 改进值检索，再以 IVE 隐式扩展稀疏参数。官方实验称，在参数与激活量相同时，其性能优于 MoE，推理速度提升 2 至 6 倍、成本最高降低 83%；在常见批量下，访存成本接近同计算量的 Dense 模型，论文当时已被 ICLR 2025 接收。

### 用途

适合用于比较小批量推理中 MoE、PKM 与超稀疏记忆网络的访存和扩展特性，也可为记忆层并行、检索评分及虚拟到物理内存映射的架构设计提供参考。

### 证据与限制

速度与成本数字是特定实验条件下的团队自报结果；性能优势主要在 680M 和 1.6B 激活参数实验中体现，低稀疏度收益会趋于饱和，且批量达到数万时未保持通用速度优势。

[原文](https://seed.bytedance.com/en/blog/seed-research-new-ultra-sparse-architecture-reduces-inference-costs-by-up-to-83-compared-to-moe)

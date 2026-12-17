# Seed Diffusion Preview：离散扩散代码语言模型

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-07-31

博客介绍字节跳动Seed发布的实验模型Seed Diffusion Preview，以结构化代码生成验证离散扩散，采用掩码/编辑两阶段训练、约束顺序、on-policy并行解码及分块采样与KV缓存。官方实验报告代码推理达2,146 tokens/s，为同规模自回归模型的5.4倍，多项代码基准质量相当；CanItEdit pass@1为54.3，高于自回归模型的50.5。

### 用途

可用于分析扩散语言模型在训练、并行解码和系统层协同加速的设计，以及代码编辑中全局修正能力的评测思路。

### 证据与限制

结果来自官方代码域预览版实验，未验证自然语言通用能力或更广泛部署效果；速度依赖训练、分块和内部系统优化，不能直接外推到其他硬件与负载。

[原文](https://seed.bytedance.com/en/blog/seed-research-seed-diffusion-preview-released-a-diffusion-language-model-delivering-breakthrough-2-146-tokens-s-inference-speed)

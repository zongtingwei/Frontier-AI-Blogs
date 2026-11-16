# Qwen1.5-MoE：以三分之一激活参数达到7B模型性能

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-03-28

Qwen1.5-MoE-A2.7B采用细粒度专家、upcycling初始化以及共享专家与路由专家机制，总参数14.3B、激活参数2.7B。博客报告其在MMLU、GSM8K、HumanEval和多语言评测中接近7B模型，训练成本较Qwen1.5-7B降低75%，单张A100-80G上的推理速度约快1.74倍。

### 用途

可用于研究稀疏MoE架构、专家路由和从现有密集模型转换的训练策略，也提供了Transformers源代码安装及vLLM部署示例。

### 证据与限制

性能、成本和速度来自博客所述基准与单张A100-80G测试；聊天模型仍有改进空间，结果不能外推到所有硬件、任务或部署环境。

[原文](https://qwenlm.github.io/blog/qwen-moe)

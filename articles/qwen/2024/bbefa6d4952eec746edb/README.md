# Qwen1.5-110B 发布：Qwen1.5 系列首个百亿级以上模型

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-04-25

博客介绍 Qwen1.5 系列首个超过 1000 亿参数的开源模型 Qwen1.5-110B，采用与系列其他模型相同的 Transformer 解码器架构并含 GQA，支持 32K 上下文和多语言。官方评测显示基础模型 MMLU 80.4、MATH 49.6、HumanEval 52.4，与 Meta-Llama3-70B 相当；Chat 版在 MT-Bench 得 8.88、AlpacaEval 2.0 LC Win Rate 43.90，明显优于 Qwen1.5-72B-Chat。官方认为相对 72B 的提升主要来自模型规模扩大，训练配方基本未变。

### 用途

提供 110B 与 Llama-3-70B、Mixtral-8x22B 在同一批基准上的对比数据，以及规模扩展对聊天模型效果影响的具体证据，可用于研究模型规模与性能关系的参考。

### 证据与限制

分数为官方自报，模型未在内部细节上做改动，性能差异归因于规模的结论是官方判断；32K 上下文与多语言能力未附详细评测表；发布时的框架支持信息以 Qwen1.5 博客为准。

[原文](https://qwenlm.github.io/blog/qwen1.5-110b)

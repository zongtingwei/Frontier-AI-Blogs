# Qwen2.5-Coder：扩大代码训练并保留通用能力

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-19

博客介绍 Qwen2.5-Coder 的1.5B、7B及计划中的32B版本，通过源代码、文本代码对齐数据和合成数据共5.5万亿 token 扩大训练，并加入数学与通用数据。基础模型支持128K上下文和92种编程语言；Qwen2.5-Coder-Instruct 在多语言代码、代码推理、数学和通用能力评测中展示改进，7B版本在博客列出的多项指标上超过 DeepSeek-Coder-V2-Lite-Instruct。

### 用途

可用于代码生成、补全、修复、多语言编程和代码代理研究，也可作为较小代码模型与更大模型比较的基线。

### 证据与限制

性能结论限于博客列出的模型版本和 McEval、CRUXEval、数学及通用基准；32B版本当时尚在准备，评测结果不等于所有编程语言、项目或生产环境中的实际效果。

[原文](https://qwenlm.github.io/blog/qwen2.5-coder)

# Triton 1.0 发布：面向神经网络的开源类 Python GPU 编程语言

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-07-28

博客介绍 Triton 1.0，一种类 Python 的开源编程语言与编译器，让无 CUDA 经验的研究者也能写出高效 GPU 代码。它基于 Triton-IR（LLVM 中间表示），自动处理内存合并、共享内存管理和 SM 内调度，仅将跨 SM 调度留给开发者。官方称其 FP16 矩阵乘法内核约 25 行代码可媲美 cuBLAS，其融合 softmax 与部分内核比等效 Torch 实现最高快 2 倍。

### 用途

了解 Triton 与 CUDA 的分工差异（自动与手动优化项对照表）、blocked 程序表示的编译原理，以及 fused softmax、矩阵乘法内核的写法示例；适合评估是否用 Triton 编写自定义融合 GPU 内核。

### 证据与限制

当时仅支持近期 NVIDIA GPU，不支持 CPU 与 AMD GPU；性能数据为官方在 A100 上的自报结果（fused softmax 测试条件为 M=4096，Torch 为 v1.9），并非独立第三方评测；博客称内核多数情况接近专家水平，属官方表述。

[原文](https://openai.com/index/triton)

# 推出 Triton：面向神经网络的开源 GPU 编程语言

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-07-28

文章介绍 Triton 1.0，以类似 Python 的分块编程和编译器优化简化 GPU 内核开发，自动处理内存合并访问、共享内存管理和 SM 内调度。官方报告，约 25 行代码可实现性能匹配 cuBLAS 的 FP16 矩阵乘法，部分自定义内核效率最高达等价 Torch 实现的两倍，并以融合 softmax 展示减少临时内存访问的收益。

### 用途

适合希望编写专用融合内核的研究者，帮助理解分块表示、数据复用与减少中间张量如何改善性能。

### 证据与限制

加速结果针对特定内核和比较条件，不代表所有任务均获益；跨 SM 的工作划分仍需开发者设计，当时版本不支持 CPU 和 AMD GPU。

[原文](https://openai.com/index/triton)

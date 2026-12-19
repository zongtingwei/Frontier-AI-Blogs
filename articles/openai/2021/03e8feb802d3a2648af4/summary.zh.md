---
article_id: 03e8feb802d3a2648af4
source_content_hash: 673a1591f6596b8a8b50d9ff84b706865053eaa3e22fa6480bae511703e77375
generated_at: '2026-12-19T06:33:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 673a1591f6596b8a8b50
source_anchor: it can be used to write FP16 matrix multiplication kernels that match
  the performance of cuBLAS
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:24+00:00'
  source_content_hash: 673a1591f6596b8a8b50d9ff84b706865053eaa3e22fa6480bae511703e77375
  reading_scope: full_text
---

# Triton 1.0：面向神经网络的类 Python 开源 GPU 编程语言介绍

博客介绍 Triton 1.0，一种类 Python 的开源 GPU 编程语言，让无 CUDA 经验的研究者也能写出高效 GPU 代码。它自动完成内存合并、共享内存管理和 SM 内调度，仅跨 SM 调度仍需开发者处理；用块操作而非 SIMT 模型暴露实例内并行。当时研究人员已用它写出约 25 行代码、性能匹敌 cuBLAS 的 FP16 矩阵乘法内核，以及比等效 Torch 实现最高快 2 倍的内核，并以 A100 上融合 softmax（约小于 32K 列时性能优于 PyTorch v1.9 内部实现）为例说明。系统架构以基于 LLVM 的 Triton-IR 为核心，经编译后端生成 LLVM-IR 和 PTX，仅支持较新的 NVIDIA GPU，不支持 CPU 和 AMD GPU。

**阅读价值：**帮助无 CUDA 经验的开发者快速编写专用 GPU 内核，尤其适合需要融合输入输出变换（如切片、Leaky ReLU）的矩阵乘法等场景；示例代码可作为学习 Triton 编程模型（@triton.jit、块操作、指针式内存访问）的起点。

**证据与限制：**性能数据（如匹敌 cuBLAS、快 2 倍、A100 上的 softmax 结果）来自 OpenAI 自报的当时测试，具体条件未完整给出；Triton 并不必然优于通用库，其优势在于简化专用内核开发；发布时仅支持较新的 NVIDIA GPU。

[原文](https://openai.com/index/triton)

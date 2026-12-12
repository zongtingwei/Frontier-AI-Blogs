---
article_id: b5d73f91c4757f622996
source_content_hash: 304a1f1cf4e6a5d7b6a632f3e13cc68a7d9cf0142844a9f19c4a2d7a8f65e3c6
generated_at: '2026-12-11T03:18:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 304a1f1cf4e6a5d7b6a6
source_anchor: Starting from the AR Seed-Coder checkpoint before annealing, we perform
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:18:37+00:00'
  source_content_hash: 304a1f1cf4e6a5d7b6a632f3e13cc68a7d9cf0142844a9f19c4a2d7a8f65e3c6
  reading_scope: full_text
---

# Stable-DiffCoder：块扩散代码大语言模型技术报告

该报告由华中科技大学与字节跳动 Seed 团队介绍 Stable-DiffCoder，一个基于块扩散（DLLM）的 8B 代码模型。它在受控实验中复用 Seed-Coder 的架构、数据和训练流程，从 Seed-Coder 退火前检查点出发，用小块扩散（块大小 4）对约 1.3T token 做持续预训练（CPT），并采用定制 warmup（限制最大腐蚀水平并去掉 ELBO 损失权重）和块级裁剪噪声调度（保证每块至少一个被掩码 token）来稳定训练。2.5B 规模的对比实验表明：先 AR 训练压缩新知识、再 CPT 到小块扩散的课程优于直接转双向扩散。结果上，Stable-DiffCoder-8B-Base 在 HumanEval 得 79.3、MBPP 得 83.6，总体超过同规模的 AR 版 Seed-Coder；Instruct 版在 MHPP 达 42.4、BigCodeBench Full 达 54.8，在约 8B 规模的 AR 与扩散模型中处于领先，CanItEdit 编辑任务达 60.0。报告认为扩散式随机掩码可作为一种数据增强，尤其有利于低资源代码语言（如 C#、PHP）和结构化编辑任务。

**阅读价值：**适合关注扩散语言模型训练方法的读者：报告给出 AR→小块扩散→（可选）大块扩散的课程设计建议、AR→DLLM CPT 的 warmup 稳定化技巧与块级噪声调度公式，可用于复现或设计自己的块扩散训练流程；基准表格也提供约 8B 规模 AR 与 DLLM 模型的横向对比数据。

**证据与限制：**结果主要限于代码领域，报告自述其在数学推理与通用文本任务上能力可能有限；Aider 长上下文编辑场景因超出 8192 训练窗口而略逊于 AR 基线；MBXP 多语言优势在 SFT 补数据后有所减弱；CRUXEval 上仍落后 Qwen3-8B。所有分数为报告作者自报的评测结果，未经第三方复核。

[原文](https://raw.githubusercontent.com/ByteDance-Seed/Stable-DiffCoder/master/Stable_DiffCoder.pdf)

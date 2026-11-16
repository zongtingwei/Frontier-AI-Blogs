---
article_id: 3b56147f7c29702b1e42
source_content_hash: 486e1d856b135cb4476a7f01555892198a36b75035a7175329f1e5647ccf7f05
generated_at: '2026-11-16T11:05:45+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 486e1d856b135cb4476a
source_anchor: saves 95% of memory usage while using only one third more time per
  learning step
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:45+00:00'
  source_content_hash: 486e1d856b135cb4476a7f01555892198a36b75035a7175329f1e5647ccf7f05
  reading_scope: full_text
---

# DeepMind NIPS 2016论文简介（二）：序列模型、学习优化器与无监督3D

NIPS 2016论文系列第二篇，概览六篇论文：随机层序贯神经网络模型结合RNN与随机状态空间模型，可做滤波与平滑推断；将优化算法设计本身作为学习问题，学到的优化器在训练任务上超过手工设计算法并泛化到相似新任务；部分条件化的在线序列到序列模型允许在读完整个输入前输出符号；基于动态规划的内存高效BPTT在长度1000序列上节省95%内存、每步仅多用三分之一时间；面向概念压缩的序贯卷积变分自编码器将有损压缩效果与JPEG、JPEG 2000相当；从2D图像无监督学习3D结构的生成模型，无需任何3D真值标签。

**阅读价值：**对研究序列建模、元学习优化器、在线转录、RNN训练显存优化、生成式压缩和单视图3D推断的读者提供各论文的方法概要与链接。

**证据与限制：**为会议简介性质，结果均为当时报告，各方法细节与适用范围需查阅原论文。

[原文](https://deepmind.google/blog/deepmind-papers-nips-part-2)

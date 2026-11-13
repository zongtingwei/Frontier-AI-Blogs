---
article_id: f0d270fbca2eedeae418
source_content_hash: c2abb0515232c40b3d6479c5aed1788efd1d9f75b1ba47545898755335ba4944
generated_at: '2026-11-13T06:53:16+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0fb0216d02bcd9
source_anchor: These initial results are promising but not definitive, and we invite
  the community to join us
validation: schema, Chinese text, exact source anchor, source version
---

# 块稀疏 GPU 内核：支持更宽、更深的神经网络

文章介绍面向块稀疏权重发布的优化 GPU 内核，支持全连接层与卷积层，通过跳过零块计算，在固定参数与计算预算下探索更宽或更深的网络。官方报告，相近参数量的稀疏 LSTM 改善了文本生成和情感分类，IMDB 文档级错误率由既有最佳的5.91%降至5.01%；修改后的 PixelCNN++ 在 CIFAR-10 上将每维比特数从2.92降至2.90。文章也提出剪枝加速与学习稀疏结构等后续研究方向。

**阅读价值：**为稀疏架构设计提供实现思路与实验案例，尤其适合研究参数预算固定时，网络宽度、连接结构和计算效率之间的关系。

**证据与限制：**速度比较基于指定的 Titan X Pascal、CUDA 8、批量和稀疏配置，不能泛化为所有硬件或端到端任务的收益；图像实验同时改变了网络深度，初步结果也被作者明确称为非定论。

[原文](https://openai.com/index/block-sparse-gpu-kernels)

---
article_id: 288dc1f2b7856868875c
source_content_hash: bc8f3b8e356310d9d0bfc5475a9cfe779201969ef55adfa0987c2a75f4fc0113
generated_at: '2026-11-13T07:49:57+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c3934a80f929b6
source_anchor: We instead use sparse attention patterns, where each output position
  only computes weightings from a subset of input positions.
validation: schema, Chinese text, exact source anchor, source version
---

# 使用稀疏 Transformer 进行生成建模

文章介绍 Sparse Transformer，以稀疏注意力将计算复杂度从 O(N²) 降至 O(N√N)，并结合反向传播重计算和训练调整处理更长序列。官方报告了图像与文本密度建模结果，其中 CIFAR-10 和 ImageNet 64 优于表列基线，Enwik8 与表中最佳值持平。研究还展示图像补全和约五秒原始音频生成，并发布相关 GPU 内核与示例注意力函数。

**阅读价值：**为长序列模型提供注意力稀疏化、重计算节省内存及结构归纳偏置的设计参考，并展示跨数据类型的生成建模方法。

**证据与限制：**密度估计指标不等于感知质量或通用理解能力；部分无条件样本仍显异常，作者明确认为超高分辨率图像和视频的自回归生成仍不实用。

[原文](https://openai.com/index/sparse-transformer)

---
article_id: 4d5060b764b0f889a63a
source_content_hash: 6bc271f345727accfba00a075869af3343a368680b5f9d64237ad47c92ce3826
generated_at: '2026-11-16T11:07:04+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6bc271f345727accfba0
source_anchor: up to 70% faster for shorter sequences and about 1.7% faster for sequences
  exceeding 250,000 elements
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:04+00:00'
  source_content_hash: 6bc271f345727accfba00a075869af3343a368680b5f9d64237ad47c92ce3826
  reading_scope: full_text
---

# AlphaDev 用强化学习发现更快的排序算法

DeepMind 博客介绍 AlphaDev，一个基于 AlphaZero 的强化学习系统，将排序过程转化为单玩家“汇编游戏”，在底层汇编指令层面从头搜索算法。发现的排序算法使 LLVM libc++ 排序库对短序列（3-5个元素）最多提速70%，对超过25万元素的序列约提速1.7%；应用于哈希函数 9-16 字节范围时发现快30%的算法，哈希算法被放入开源 Abseil 库。博客还提到其发现可节省一条指令的“AlphaDev swap and copy moves”。

**阅读价值：**了解强化学习如何在汇编层面优化基础算法，以及“swap and copy moves”等新颖指令序列的设计思路；对算法优化和编译器底层开发有参考意义。

**证据与限制：**速度提升数据来自 DeepMind 在特定测试场景下的报告，实际收益取决于使用场景；博客指出在汇编空间优化随算法规模增大会受限，官方当时正探索直接在 C++ 等高级语言中优化。

[原文](https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms)

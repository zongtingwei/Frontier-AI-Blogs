---
article_id: 6f2250984975a223cf08
source_content_hash: f4dda60078aa3e88de1cc85698dc24f9179cc9ebcabe2a2414e8ac9bf2062e22
generated_at: '2026-11-16T11:12:20+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f4dda60078aa3e88de1c
source_anchor: During its training, AlphaZero learned to recognise patterns in tasks
  coming into the data centers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:19+00:00'
  source_content_hash: f4dda60078aa3e88de1cc85698dc24f9179cc9ebcabe2a2414e8ac9bf2062e22
  reading_scope: full_text
---

# MuZero、AlphaZero与AlphaDev优化计算系统

博客回顾强化学习在计算系统中的应用：电路神经网络结合模拟退火，在IWLS 2023竞赛82%的电路设计题上给出最佳方案；AlphaZero用于Borg实验，使数据中心未充分利用硬件比例最多降低19%，MuZero用于YouTube压缩，在不损失视觉质量下降低4%码率。AlphaDev发现的排序算法相对当时C++库在短序列上提速70%、超过25万元素序列约提速1.7%，9至16字节数据中心哈希函数效率提高30%，相关代码被加入LLVM和Abseil。

**阅读价值：**为芯片设计、数据中心调度、视频编码和基础算法优化提供具体案例，便于按任务比较搜索、强化学习及其实际部署路径。

**证据与限制：**结果来自不同任务的官方报告，电路与数据中心部分含早期研究和实验性试验，不能据此推断统一的通用优化能力；提速数字也依赖各自序列长度、函数范围和基线。

[原文](https://deepmind.google/blog/muzero-alphazero-and-alphadev-optimizing-computer-systems)

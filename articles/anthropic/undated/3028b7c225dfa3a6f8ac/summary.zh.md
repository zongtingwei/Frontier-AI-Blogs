---
article_id: 3028b7c225dfa3a6f8ac
source_content_hash: 59648e0df29e69bb73da3c4f3a8e2148b76d1dd2b54fd46c1d901751bd835448
generated_at: '2026-11-13T08:14:42+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: aafc8996cf1c0f
source_anchor: We wonder if it might be possible to answer both of these questions
  at once
validation: schema, Chinese text, exact source anchor, source version
---

# 电路研究进展：2023年5月

这篇更新围绕叠加表征展开，介绍用字典学习从模型激活中提取特征，以及以稀疏编码和字典的总信息量探索特征数量的思路；合成实验中，真实因子数对应的解位于率失真权衡前沿。文章还讨论字典学习的偏置与伪特征风险，展示玩具模型中的跨注意力头电路叠加和特征流形离散化，并汇总机制可解释性相关研究。

**阅读价值：**有助于理解稀疏特征提取中的定义、字典规模和解码假设问题，也提醒研究者避免孤立解释单个注意力头。

**证据与限制：**属于非正式研究笔记，核心实验多为合成数据或玩具模型；作者尚未确认稀疏分解揭示真实模型的根本特征，部分几何和离散化现象也可能涉及优化问题。

[原文](https://transformer-circuits.pub/2023/may-update/index.html)

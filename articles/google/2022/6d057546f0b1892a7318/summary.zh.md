---
article_id: 6d057546f0b1892a7318
source_content_hash: de35cd248fdd88e125d18bb4e0372928d2f49793539ced021013db3e57159c19
generated_at: '2026-11-16T11:12:04+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: de35cd248fdd88e125d1
source_anchor: NEVIS’22 is actually composed of 106 tasks extracted from publications
  randomly sampled from the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:04+00:00'
  source_content_hash: de35cd248fdd88e125d18bb4e0372928d2f49793539ced021013db3e57159c19
  reading_scope: full_text
---

# NEVIS’22：106项任务的持续视觉学习基准

NEVIS’22将过去三十年主要计算机视觉会议论文中随机抽取的数据整理为106个按时间排列的监督分类任务，并配套评估协议、初始基线和开源代码。它同时考察错误率与以浮点运算数衡量的计算量，要求模型利用既有知识更高效地学习后续任务；初步实验显示，利用跨任务结构的迁移学习和精细微调，尤其结合大型预训练模型时，具有较好的准确率—效率折中。

**阅读价值：**为持续学习提供可复现、按时间累积任务的比较环境，可同时检验知识迁移、后续任务错误率和计算成本，并复用其基线与代码。

**证据与限制：**基准只覆盖所采样的视觉分类任务，任务顺序反映历史研究兴趣，不代表开放世界持续学习；浮点运算量也不等于实际时延或能耗。微调优势来自初始实验，不能推及所有架构和任务。

[原文](https://deepmind.google/blog/benchmarking-the-next-generation-of-never-ending-learners)

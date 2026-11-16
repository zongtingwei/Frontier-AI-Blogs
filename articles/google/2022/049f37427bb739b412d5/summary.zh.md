---
article_id: 049f37427bb739b412d5
source_content_hash: 8b7e1cda1284b29c0c2183ff7422907a55cef5e8995fb480907fe990ef40b7ce
generated_at: '2026-11-16T11:05:02+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8b7e1cda1284b29c0c21
source_anchor: AlphaCode achieved an estimated rank within the top 54% of participants
  in programming competitions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:02+00:00'
  source_content_hash: 8b7e1cda1284b29c0c2183ff7422907a55cef5e8995fb480907fe990ef40b7ce
  reading_scope: full_text
---

# AlphaCode：AI在编程竞赛中达到中位数选手水平

博客介绍AlphaCode系统，它使用基于transformer的语言模型大规模生成C++和Python程序，再通过过滤、聚类和重排筛选出10个候选程序提交。在Codeforces的10场（晚于训练数据的）真实竞赛模拟评测中，AlphaCode达到约中位数参赛者水平，估计排名位于前54%。相关论文发表于Science，竞赛数据集已在GitHub开源。

**阅读价值：**了解AI代码生成在需要算法设计与逻辑推理任务上的能力边界，以及大规模采样加过滤的技术路线；开源数据集可用于代码生成研究。

**证据与限制：**结果为模拟参赛的估计排名，未真正夺冠；性能基于2022年评测，博客指出其能力与人类创造性解题仍有差距。

[原文](https://deepmind.google/blog/competitive-programming-with-alphacode)

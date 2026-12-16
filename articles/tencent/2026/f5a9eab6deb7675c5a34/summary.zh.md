---
article_id: f5a9eab6deb7675c5a34
source_content_hash: a1c3ba73ed4f9365cecaa397eb849d316a72bb08ee82baf5a8af6cb665c5a64f
generated_at: '2026-12-16T04:23:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a1c3ba73ed4f9365ceca
source_anchor: models solve only 17.2% of tasks on average. Even the best-performing
  model, GPT-5.1, solves only 23.7%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:35+00:00'
  source_content_hash: a1c3ba73ed4f9365cecaa397eb849d316a72bb08ee82baf5a8af6cb665c5a64f
  reading_scope: full_text
---

# CL-bench：评估语言模型“情境学习”能力的基准技术报告

腾讯混元团队与复旦大学联合发布的技术报告提出 CL-bench，用于评估语言模型的 context learning（情境学习）能力，即从复杂任务情境中习得预训练之外的新知识并据此解题。基准由领域专家构建，包含 500 个复杂情境、1,899 个任务和 31,607 条验证 rubric，每任务平均 16.6 条 rubric，情境平均 10.4K tokens，最长 65K；情境分四大类：领域知识推理、规则系统应用、程序化任务执行、经验发现与模拟，细分 18 个子类。为避免预训练数据污染，情境通过虚构创作、修改现有知识、纳入冷门新兴内容三种方式构造；无情境消融实验中 GPT-5.1 解题率降至 0.9%，证明任务依赖情境。评测以 GPT-5.1 作为 rubric 验证器，采用严格的全通过判分标准。对十个前沿模型的评测显示平均解题率仅 17.2%，最佳模型 GPT-5.1 为 23.7%；经验发现与模拟类最难，平均仅 11.8%。错误分析显示主要失败模式是忽略情境（context ignored，普遍超过 55%）和误用情境（普遍超过 60%），格式错误也占 30% 以上；报告还发现解题率随情境长度增加而下降，长上下文推理和指令遵循是必要但不充分条件。

**阅读价值：**可用于了解当前前沿模型在“从情境中学习新知识”这一能力上的量化差距与失败模式；对构建含新知识的评测集、设计 rubric 驱动的自动评估流程，以及训练面向情境学习的数据与课程方案，报告提供了可参考的构建管线与分析框架。

**证据与限制：**结果基于报告自建基准与以 GPT-5.1 作为验证器的自动评分，模型成绩经三次运行平均并报告标准差，但 LLM 评分仍可能引入偏差；未建立人类基线；覆盖面限于文本情境、18 个子类，不涵盖多模态与长程交互动态；报告结论是对该基准上的表现，不能直接推广为真实部署场景中的通用能力结论。

[原文](https://arxiv.org/pdf/2602.03587)

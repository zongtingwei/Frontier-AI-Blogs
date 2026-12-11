---
article_id: bb4559fb85eefb33bf8c
source_content_hash: a2371df62a3a0261d15e5f1642da8b2600d64a3828c43259b87c347d7fea40d2
generated_at: '2026-12-11T03:02:21+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a2371df62a3a0261d15e
source_anchor: as many as six distinct strategies emerge
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:02:21+00:00'
  source_content_hash: a2371df62a3a0261d15e5f1642da8b2600d64a3828c43259b87c347d7fea40d2
  reading_scope: full_text
---

# 多智能体博弈中的自发工具使用

博客介绍OpenAI在模拟捉迷藏环境中通过多智能体自博弈训练的研究：藏方与寻方仅有基于团队的奖励，无任何使用物体的显性激励，却在对抗中依次涌现出六种策略与反策略（含使用箱体、坡道等工具行为）。训练沿用OpenAI Five和Dactyl的基础设施，采用实体中心的注意力表征、自博弈和Proximal Policy Optimization，大规模批次训练对策略进阶至关重要。博客报告8k和16k批次规模在给定episode数内未达到第4阶段（ramp defense），而32k及以上可达该阶段；增大批次主要大幅缩短收敛所需墙钟时间，对样本效率影响不大。

**阅读价值：**可用于理解多智能体竞争如何通过autocurriculum自发产生工具使用行为；文中与基于计数的内在动机探索的对比，以及关于多智能体评测指标局限和迁移任务套件的讨论，对设计无监督技能学习和多智能体环境评测有参考价值。

**证据与限制：**结果来自OpenAI当时的模拟物理环境实验，属研究性报告；迁移测试显示隐藏技能难以在少量样本下泛化到其他任务，博客自认迁移效果有限；结论为作者观点，不表示该方法可直接应用于真实场景。

[原文](https://openai.com/index/emergent-tool-use)

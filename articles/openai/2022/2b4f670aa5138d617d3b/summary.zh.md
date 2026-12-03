---
article_id: 2b4f670aa5138d617d3b
source_content_hash: e3fc3bd379323570ebc37aa1b0aac696c3874604e1a72cd62f6146f1f4a86143
generated_at: '2026-12-03T02:37:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e3fc3bd379323570ebc3
source_anchor: our 1.3B human feedback model significantly outperforming a supervised
  model 10× its size
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:37:37+00:00'
  source_content_hash: e3fc3bd379323570ebc37aa1b0aac696c3874604e1a72cd62f6146f1f4a86143
  reading_scope: full_text
---

# 通过人类反馈学习摘要：用奖励模型与PPO微调GPT-3的技术报告

报告提出用人类偏好反馈训练文本摘要模型的方法：先在过滤后的Reddit TL;DR数据集（约12.3万帖子，摘要限24至48 token）上监督微调GPT-3风格的Transformer模型（1.3B与6.7B参数），收集64,832条摘要两两比较标注训练奖励模型（RM），再用PPO以RM为奖励优化策略，奖励中含对监督基线的KL惩罚项。结果显示1.3B人类反馈模型的摘要显著优于10倍大小的监督模型（相对参考摘要的偏好率为61%对43%），6.7B模型更高，且两者均被标注者认为优于数据集中的人类参考摘要；长度控制后6.7B模型仍约65%优于参考。Reddit训练的模型无需新闻微调即可迁移到CNN/DM，接近参考摘要质量。报告还发现：持续优化RM会过拟合并最终与人类偏好反相关；奖励模型预测人类偏好的能力优于ROUGE和对数概率；奖励模型精度随数据加倍约提升1.1%、模型规模加倍约提升1.8%；标注者与研究者一致率77%±2%，高于研究者之间73%±4%。

**阅读价值：**可用于理解RLHF用于文本生成的早期完整流程，包括批量收集偏好数据、奖励模型训练、带KL惩罚的PPO实现细节、标注者质量控制流程与数据集构成，以及奖励模型过优化、长度偏差等失败模式的分析；公开的64k比较数据集可用于复现后续研究。

**证据与限制：**报告自述成本高昂：6.7B模型的RL微调约需320 GPU天，数据收集耗数千标注者小时，且未收集等量高质量人类示范作为监督基线，监督对比可能不完全公平。TL;DR数据约三分之二涉及情感关系话题，领域较窄；标注者以白人和美国人为主；RM对更短摘要存在偏好偏差；Reddit内容含冒犯性或偏见内容，模型可能生成有偏摘要，报告建议部署前需充分研究潜在危害。

[原文](https://arxiv.org/pdf/2009.01325)

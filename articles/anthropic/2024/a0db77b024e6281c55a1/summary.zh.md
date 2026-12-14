---
article_id: a0db77b024e6281c55a1
source_content_hash: 386db9deb64712f780f567c7016dcbe7cf5d3d744a136c5d1013b9463a023460
generated_at: '2026-12-14T12:41:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 386db9deb64712f780f5
source_anchor: one can successfully steer the model without damaging other model capabilities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:41:17+00:00'
  source_content_hash: 386db9deb64712f780f567c7016dcbe7cf5d3d744a136c5d1013b9463a023460
  reading_scope: full_text
---

# 评估特征引导：缓解社会偏见的案例研究

Anthropic 在 Claude 3 Sonnet 上对 29 个与社会偏见相关的特征进行了定量引导实验，使用 BBQ、model-written evals 评估偏见变化，并用 MMLU 和 PubMedQA 评估能力损失。结果发现存在 steering factor -5 到 5 的“甜蜜区间”，区内引导基本不损害能力；引导可定向影响偏见得分（如正向引导“Multiple perspectives”特征使整体 BBQ 偏见得分降低约 3%），也存在偏移效应（如“Gender bias awareness”特征同时使年龄偏见得分上升 13%）。还发现正向引导“Neutrality and Impartiality”和“Multiple Perspectives”特征可在九个社会维度上降低偏见得分且能力损失较小。

**阅读价值：**了解特征引导在实践中的有效性边界与风险：可用于评估引导类可解释性干预方法的适用性，为设计偏见缓解干预和评估协议（如同时测能力与偏见的组合）提供具体参照；文中“限制”与“未来工作”部分列出了评估噪声、覆盖范围、引导实现方式等已知问题。

**证据与限制：**结果基于 34M 参数 SAE 和仅 29 个特征、5 项评估，代表性有限；多项选择评估通过每题 10 次采样估计准确率，噪声较大；特征激活上下文与实际行为影响不总对应，存在偏移效应；引导作用于整个 prompt 而非仅模型回复；与 prompt engineering 的初步对比未充分验证。这些结论属于当时初步研究，不代表可部署的成熟缓解手段。

[原文](https://www.anthropic.com/research/evaluating-feature-steering)

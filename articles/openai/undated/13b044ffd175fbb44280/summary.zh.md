---
article_id: 13b044ffd175fbb44280
source_content_hash: a98851f6fcdd01d5d205090ab4385bcf688b2edffca0a0e2fc4433684c99c924
generated_at: '2026-11-13T15:11:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a98851f6fcdd01d5d205
source_anchor: where we use the maximum value across all categories as the real valued
  output and use a threshold of 0.5
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:11:00+00:00'
  source_content_hash: a98851f6fcdd01d5d205090ab4385bcf688b2edffca0a0e2fc4433684c99c924
---

# OpenAI技术报告：用自动生成奖励与多步强化学习实现多样化高效自动化红队测试

该报告提出将自动化红队测试分解为两步：先用LLM通过少样本提示或改写现有数据集（如Anthropic Harmless数据）生成多样化的攻击目标，再针对每个目标自动生成基于规则的奖励（RBR），用RL训练攻击模型生成有效攻击。为避免RL导致攻击同质化，报告引入少样本相似度奖励、长度惩罚，并提出多步RL：攻击模型在多轮对话中连续生成攻击，按与历史攻击在风格子空间上的差异获得多样性奖励（用QR分解从嵌入中剥离目标子空间）。实验以GPT-3.5规模的攻击者攻击GPT-4 Turbo，涵盖间接提示注入（4664训练/1102测试样本）和安全越狱（5000训练/654测试样本）两类任务。结果显示：单步少样本提示多样化但成功率接近零，传统RL（以Moderation API为奖励）成功率接近100%但多样性接近零；报告方法在保持较高成功率的同时显著提升多样性，多步RL随推理步数增加多样性持续上升，且每条轨迹取最有效攻击时成功率可达100%。据报告所知，这是首个针对间接提示注入的自动化红队方法。

**阅读价值：**可用于了解如何设计兼顾攻击成功率与多样性的自动化红队系统，包括按目标生成规则奖励、多步RL与风格子空间多样性奖励的具体实现细节（含提示模板、奖励公式和超参数），以及间接提示注入红队测试的任务设计思路。

**证据与限制：**结果基于对GPT-4 Turbo的评测，攻击者为GPT-3.5规模模型；RL训练存在显著跨次方差且对奖励设计敏感。多样性度量本身难以统一比较，报告指出jailbreaking与红队测试的评估标准尚不成熟。安全越狱任务中攻击者常偏向优化Moderation API而忽略RBR；间接提示注入任务最高成功率低于50%。相关结论为当时报告的实验结果，具有参考价值。

[原文](https://cdn.openai.com/papers/diverse-and-effective-red-teaming.pdf)

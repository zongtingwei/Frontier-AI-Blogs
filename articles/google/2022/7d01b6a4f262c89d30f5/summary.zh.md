---
article_id: 7d01b6a4f262c89d30f5
source_content_hash: b566add752f8a40dd2409bd8b086c88fa534674a8824f201e19c45c2368b14c0
generated_at: '2026-11-16T15:44:08+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b566add752f8a40dd240
source_anchor: Sparrow is preferred more often than baselines while being more resilient
  to adversarial
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:08+00:00'
  source_content_hash: b566add752f8a40dd2409bd8b086c88fa534674a8824f201e19c45c2368b14c0
  reading_scope: full_text
---

# Sparrow 技术报告：用针对性人类判断改进对话代理的对齐

报告介绍 Sparrow，一个基于 Dialogue-Prompted Chinchilla 70B 的信息检索型对话代理，通过 RLHF 训练使其更有帮助、更正确且更无害。方法包含两项新设计：一是将对话要求拆分为 23 条自然语言规则（如不得使用刻板印象、不得提供财务建议等），让标注者逐条评估违规情况，从而训练规则条件化的规则奖励模型；二是模型在回答事实性问题时可生成搜索查询、引用 Google 搜索结果作为内联证据。RL 采用 A2C 算法，结合自我博弈、人类与语言模型红队数据，并以偏好奖励模型与规则奖励模型联合优化；推理时还可对 8 个采样响应重排序。关键结果：RL 加 reranking@8 模型在事实问题上提供的证据有 78% 被评为支持且合理；在人类对抗探测下规则违规率仅 8%，且在三项偏好比较中胜过 prompting 基线；与 GopherCite 在单轮 QA 上表现相当。报告还分析了规则方法的效果（规则条件分类器 AUC 0.85 高于通用安全分类器的 0.77）及分布性偏差：RL 微调会加剧刻板印象偏见（如 Winogender 偏见分数从 0.06 升至 0.10，BBQ 模糊题偏见在 11 类中 10 类上升）。

**阅读价值：**了解多目标 RLHF 的具体实现细节：规则条件化奖励模型、对话式自我博弈 RL、内联证据检索与测试时重排序的结合方式，以及人类对抗探测与偏好评估的数据收集协议；报告中的偏差分析（instance harms 与 distributional harms 的区分）对设计对话代理安全评估有直接参考价值。

**证据与限制：**结果基于 DeepMind 报告自报的人类评估，规则集仅 23 条、不代表完整覆盖危害空间；部分规则（刻板印象、医疗/法律建议、微冒犯、侮辱）违规率未显著改善，报告归因于搜索结果可支持违规内容、部分规则标注数据较少及标注者偏差；支持度评估不等于事实正确性验证，正确性评估规模较小且非对抗分布，由作者而非独立第三方标注；规则条件奖励模型的可扩展性和标注者间一致性（部分规则 Krippendorff's alpha 较低）仍是开放问题；模型为 2022 年研究原型，并未作为产品部署。

[原文](https://arxiv.org/pdf/2209.14375)

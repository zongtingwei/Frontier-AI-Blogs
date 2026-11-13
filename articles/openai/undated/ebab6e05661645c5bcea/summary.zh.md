---
article_id: ebab6e05661645c5bcea
source_content_hash: d0aa48f88438e79956eb66ba3925d2d07a939b748cedaf161b32b38870560d33
generated_at: '2026-11-13T14:57:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d0aa48f88438e79956eb
source_anchor: we give a high-level overview of the safety processes OpenAI adopted
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:45+00:00'
  source_content_hash: d0aa48f88438e79956eb66ba3925d2d07a939b748cedaf161b32b38870560d33
---

# GPT-4 System Card：GPT-4 系统卡安全评估与缓解措施报告

报告是OpenAI发布的GPT-4 System Card，分析GPT-4的安全挑战与部署准备。模型于2022年8月完成训练，报告对比了仅做指令微调的GPT-4-early与经RLHF及规则奖励模型（RBRM）等缓解后的GPT-4-launch。OpenAI组织超过50名外部专家在虚假信息、隐私、网络安全、核生化武器扩散、经济影响等领域进行红队测试；ARC对模型自主复制与获取资源的能力做了初步评估，认为该版本很可能尚不具备此能力。缓解措施包括预训练数据过滤、RLHF微调、训练分类器与监测流程：与GPT-3.5相比，GPT-4对违规内容请求的响应倾向降低82%，敏感请求合规响应提高29%，RealToxicityPrompts有毒输出率从6.48%降至0.73%，TruthfulQA准确率约60%。报告同时指出缓解措施仍然脆弱，越狱攻击（如对抗性系统消息）可绕过部分安全机制。

**阅读价值：**了解当时GPT-4的安全风险评估方法（专家红队、量化评测）、RLHF与RBRM等缓解技术细节，以及官方自报的安全指标和已知局限，可作为模型安全评估与系统卡写作的参考案例。

**证据与限制：**为OpenAI官方自报评估，红队成员以英语、西方国家背景为主，缓解措施主要针对英语设计；文中示例为挑选案例而非全面评测；ARC评估基于未做任务微调的早期模型版本，非最终部署版本；网络与生化等领域结论为定性红队发现，未评估实际滥用概率。

[原文](https://cdn.openai.com/papers/gpt-4-system-card.pdf)

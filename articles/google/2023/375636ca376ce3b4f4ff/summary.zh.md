---
article_id: 375636ca376ce3b4f4ff
source_content_hash: ddab7cd70e897ceb79b2898c46722f201ec1dd57875b65b5cd60b49c457c195e
generated_at: '2026-11-16T11:07:04+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ddab7cd70e897ceb79b2
source_anchor: developers must evaluate for dangerous capabilities and alignment (see
  below)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:04+00:00'
  source_content_hash: ddab7cd70e897ceb79b2898c46722f201ec1dd57875b65b5cd60b49c457c195e
  reading_scope: full_text
---

# 针对新型AI风险的早期预警框架

DeepMind 博客介绍一个评估通用AI模型极端风险（如操纵、欺骗、网络攻击等危险能力）的评估框架，由剑桥、牛津、多伦多、蒙特利尔大学及 OpenAI、Anthropic 等机构合作完成。框架建议开发者评估模型的“危险能力”和“对齐”两方面，并以经验法则提出：若模型具备足以造成极端伤害的能力组合，应视其为高度危险，部署需展示极高安全标准。博客还给出将评估嵌入训练与部署决策的蓝图，包括负责任训练、负责任部署、透明度和适当安全四项用途。

**阅读价值：**为AI开发者与政策研究者提供评估极端风险的结构化思路和决策流程蓝图，可用于设计模型评估与治理流程。

**证据与限制：**这是研究性框架建议，属于参考价值，尚不构成可捕获所有风险的成熟评估体系；博客明确指出模型评估并非万能，部分风险依赖模型外部的社会、政治、经济因素，需与其他风险评估工具结合。

[原文](https://deepmind.google/blog/an-early-warning-system-for-novel-ai-risks)

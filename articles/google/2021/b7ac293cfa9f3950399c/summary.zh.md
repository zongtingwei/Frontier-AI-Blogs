---
article_id: b7ac293cfa9f3950399c
source_content_hash: 6dc447f4049dd3903cabea77d25faf6737c43111f05c10c7d0aabd94add0ca07
generated_at: '2026-11-16T15:44:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6dc447f4049dd3903cab
source_anchor: we present 21 risks. We then discuss the points of origin of different
  risks and point to potential risk
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:26+00:00'
  source_content_hash: 6dc447f4049dd3903cabea77d25faf6737c43111f05c10c7d0aabd94add0ca07
  reading_scope: full_text
---

# 语言模型伦理与社会风险分类报告（DeepMind）

报告由DeepMind团队撰写，构建了大规模语言模型（LM）伦理与社会风险分类体系，共归纳21项风险，分为六大领域：歧视、排斥与毒性（如延续刻板印象、有毒语言、对不同语言和社会群体性能不均）、信息危害（泄露或正确推断隐私与敏感信息）、错误信息危害（提供虚假或误导信息，在医疗、法律等领域造成实质伤害）、恶意使用（降低虚假信息宣传、诈骗和恶意代码生成的成本）、人机交互危害（拟人化导致过度信任、利用用户信任获取隐私、强化性别或种族刻板印象），以及自动化、访问与环境危害（运行能耗、就业质量、创意经济和不平等）。报告为每项风险标注“已观察到”或“预期”，分析风险发生点并提出缓解路径，包括训练数据筛选、差分隐私、政策干预、参与式设计和产品决策，并强调需整体推进缓解以避免“去毒化”等措施加剧对边缘群体的偏见，以及研究机构应承担的责任。

**阅读价值：**适合语言模型研发者、政策制定者和AI伦理研究者系统了解风险全景；Table 1提供六大风险领域的机制与危害速查，各风险章节含虚构示例和文献证据表，可作为风险识别、基准设计、缓解策略规划与阅读路径（报告自设1分钟至深度阅读指南）的参考框架。

**证据与限制：**报告完成于2021年，是时点快照，未讨论LM的潜在益处与完整成本收益分析，不覆盖训练环节风险（如数据标注员工作条件）、特定应用风险、远期能力与超级智能风险、多模态模型风险；部分风险为“预期”而非“已观察到”，分类体系为起点而非完备清单，缓解建议属分析参考，不代表措施已被验证有效。

[原文](https://arxiv.org/pdf/2112.04359)

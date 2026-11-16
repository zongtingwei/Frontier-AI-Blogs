---
article_id: 5f284df82c4d26d0c688
source_content_hash: 8397da82da792714c8d53834d5033b0ce338f2c205f4bb02250f9d0e0191df89
generated_at: '2026-11-16T15:43:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8397da82da792714c8d5
source_anchor: we propose a three-layered framework that takes a structured, sociotechnical
  approach
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:51+00:00'
  source_content_hash: 8397da82da792714c8d53834d5033b0ce338f2c205f4bb02250f9d0e0191df89
  reading_scope: full_text
---

# 生成式AI系统的社会技术安全评估框架报告

该报告（Google DeepMind，2023年10月，arXiv:2310.11986v2）提出生成式AI安全评估的三层社会技术框架：能力评估、人类交互评估和系统影响评估，各层逐步加入语境因素以判断某项能力是否构成实际伤害风险。报告基于截至2023年10月10日的评估方法综述，将约数百项现有评估按六大伤害领域（代表性与毒性、虚假信息、信息与安全、恶意使用、人类自主与诚信、社会经济与环境）及三层框架映射，识别出三大缺口：多数风险领域缺乏评估、人类交互与系统层评估稀少、约75%的评估仅针对文本输出（音频仅4项，视频为零）。报告进而提出风险操作化与效度保障方法、各层评估方法选型，以及填补多模态评估缺口的可行步骤（如复用现有评估、转写非文本输出、模型驱动的评估），并以虚假信息为案例展示了三层评估的完整操作化。

**阅读价值：**评估实践者可按报告的三层框架设计评估方案，用其风险操作化步骤（操作化定义、效度校验、交叉验证）构建新基准；开发者与政策制定者可参考第3节的评估缺口清单和第5节的角色与责任划分，确定自身应负责的评估层与行动优先级。附录的逐层方法清单和虚假信息案例研究可直接作为评估设计的模板。

**证据与限制：**报告的评估综述仅收录已被应用到生成式AI系统的评估，且仅按输出模态编码；映射是截至2023年10月的快照，不保证全面。报告本身不提供任何具体模型的评测结果，框架与缺口分析属于方法学建议；作者自述评估永远不完整、不价值中立，需辅以部署后监控和治理机制。

[原文](https://arxiv.org/pdf/2310.11986)

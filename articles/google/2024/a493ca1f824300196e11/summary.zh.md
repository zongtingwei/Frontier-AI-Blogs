---
article_id: a493ca1f824300196e11
source_content_hash: 93f319dad66c117caf1e03452e8bdb0dcedb32a444c6800f20aaa78802fa7848
generated_at: '2026-11-16T11:28:24+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 93f319dad66c117caf1e
source_anchor: Once the questions have been answered, the tool will immediately provide
  a report highlighting specific risks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:28:24+00:00'
  source_content_hash: 93f319dad66c117caf1e03452e8bdb0dcedb32a444c6800f20aaa78802fa7848
  reading_scope: full_text
---

# SAIF 风险评估：以问卷生成 AI 安全检查清单

博客介绍当时推出的 SAIF Risk Assessment，通过问卷了解 AI 系统的训练、调优、评估、模型与数据访问控制、攻击防护及智能体情况，并即时生成定制风险报告。报告依据回答列出数据投毒、提示注入、模型来源篡改等风险，解释判定理由并建议缓解措施；互动风险地图展示风险在开发流程中的引入、利用与缓解方式，该工具也对应 CoSAI 的 AI 风险治理工作方向。

**阅读价值：**可作为 AI 项目安全自查的参考框架，将抽象安全原则转化为待核查风险、控制措施和整改讨论事项。

**证据与限制：**评估依据提交者的问卷回答，原文未说明会直接检测系统，也未提供风险识别准确率或缓解措施有效性的实测数据。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/google-ai-saif-risk-assessment)

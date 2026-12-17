---
article_id: 9fe6d2ae73e55f52b807
source_content_hash: d4834a9e22e1abc7bc08bbd150098ba3f34f63eea0c8e9d7ddf371304717984c
generated_at: '2026-12-17T05:39:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d4834a9e22e1abc7bc08
source_anchor: Embedded assessments give independent experts deep access to a lab's
  internal models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:39:05+00:00'
  source_content_hash: d4834a9e22e1abc7bc08bbd150098ba3f34f63eea0c8e9d7ddf371304717984c
  reading_scope: full_text
---

# OpenAI 宣布第一阶段嵌入式独立安全评估安排

OpenAI 官方博客宣布与四家独立评估机构——Apollo Research、METR、Transluce 和 Goodfire——签署第一阶段嵌入式评估协议，让外部专家深度访问内部模型、训练检查点、代码、监控系统和研究人员，以评估模型对齐与防护措施的有效性。各家分工明确：Apollo 检验模型是否可能隐蔽违背开发者意图及防护能否检测此类行为，METR 聚焦最大规模 RL 训练的对齐评估与监控压力测试，Transluce 审查后训练对齐评估的质量与覆盖，Goodfire 用可解释性平台辅助训练监控与调试。博客还公开了评估协议，包括现场安全环境、SSC 监督与争议解决、员工访谈与证明机制、利益冲突披露、冷静期及负责任披露延迟等安排。

**阅读价值：**帮助读者了解嵌入式评估的具体运作方式：各机构分别评估哪些安全主张、可获得哪些内部资源，以及访问权限、监督、发布与披露流程如何设计；对研究安全治理和第三方评估机制设计有直接参考价值。

**证据与限制：**该内容为 OpenAI 官方自述，评估尚处早期阶段，博客承认会面临技术访问、安全协议演变等未预期问题；Transluce 后续约八周评估与 METR 更广的监控评估均尚待双方商定；协议条款可能随经验演进调整，且公开报告允许 OpenAI 删除机密信息或请求延迟披露。

[原文](https://openai.com/index/our-first-phase-of-embedded-assessments)

---
article_id: b50a8c9898f5648bc2c8
source_content_hash: 8dab152a9f4b488b6eaf799374153f6d40f608a4d8432ef722235ef618d2fb0b
generated_at: '2026-11-13T15:42:08+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 8dab152a9f4b488b6eaf
source_anchor: We note that Codex does not guarantee correctness or soundness of any
  solutions produced.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:42:08+00:00'
  source_content_hash: 8dab152a9f4b488b6eaf799374153f6d40f608a4d8432ef722235ef618d2fb0b
---

# 代码生成大语言模型的能力评估与危害分析框架

报告以当时的 Codex 及其 API 为案例，提出先评估生成能力、再开展危害分析的方法：依据自然语言需求的抽象层级与复杂度，考察变量依赖、时序推理、并发、非确定性、信息流约束及自动架构设计，而不只评价输出代码的正确性或复杂度。定性评估发现，Codex 对两三个变量的关系、常见狭窄任务及机器学习模板代码表现较好，但面对四个及以上变量关系、陌生的复杂需求和跨模块架构时存在困难，已测试的并发结果未能正确满足公平性、原子性或同步要求，且输出可能包含语法错误与未定义对象。报告据此结合四档危害严重性和五档发生可能性建立风险指数，分析偏见、不安全代码、过度信任、法律责任及经济环境影响，提出文档说明、访问限制、输出过滤、代码分析、数据治理与长期模型改进等措施；同时强调评估依赖专家判断、结果受提示与训练分布影响，缓解措施降低风险的幅度仍待验证，需要持续监测具体应用。

**阅读价值：**可用于设计超出单函数正确率的代码模型评测，并组织跨安全、工程、政策与法律团队的风险登记，将能力缺陷、潜在损害、控制措施和验证要求对应起来，为部署审查提供参考。

**证据与限制：**结论针对报告当时的 Codex，不代表后续模型能力；能力评估主要是定性观察，未给出可推广的统计成功率。风险清单并不穷尽，发生概率与控制效果缺乏充分定量证据，示例风险指数不能视为已验证的真实事故概率或安全保证。

[原文](https://arxiv.org/pdf/2207.14157)

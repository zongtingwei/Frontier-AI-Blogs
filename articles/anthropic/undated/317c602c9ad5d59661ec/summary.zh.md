---
article_id: 317c602c9ad5d59661ec
source_content_hash: d2f8d5b70875c8d069b1c60aff04f6694198c8587440eb4518677443c0c42fcf
generated_at: '2026-12-13T12:39:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d2f8d5b70875c8d069b1
source_anchor: After we integrated everything into one tool all the engineers use,
  the time dropped.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:39:38+00:00'
  source_content_hash: d2f8d5b70875c8d069b1c60aff04f6694198c8587440eb4518677443c0c42fcf
  reading_scope: full_text
---

# Delight.ai AI/ML 团队用 Claude Code 构建内部工具的案例访谈

博客是 Anthropic 客户案例，采访 Sendbird AI/ML 工程师 Clara Park。团队用 Claude Code 构建对话调试器和回归测试工具，用于在上线前大规模测试客服 AI 代理；修复生产问题的周期从约一周缩短到一到两天，团队每周 PR 创建与合并量从约 700/600 翻倍到约 1.6K/1.3K。代理运行在多模型架构上，用内部测试集选模型，并用 Claude Opus 分析生产会话、聚类问题并生成修复建议；基础设施为 Amazon Bedrock 与 Anthropic 直连 API 双路由，由内部代理按延迟和错误率分配请求。

**阅读价值：**了解客服 AI 团队如何用 Claude Code 搭建调试与回归测试工作流、按任务标准选择模型、以及双路由提升可靠性的工程实践，可参考其内部测试集构建和多步分析管线的思路。

**证据与限制：**数据来自企业自报（采访口述），未经第三方核实；效率提升与团队整体变化相关，未必完全归因于 Claude Code。案例面向特定客服场景，工具与架构不一定适用于其他业务。

[原文](https://claude.com/customers/delightai-qa)

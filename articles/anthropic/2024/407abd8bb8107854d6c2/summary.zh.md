---
article_id: 407abd8bb8107854d6c2
source_content_hash: fcdd4350c950cdfd85a5e18078d0da5bf6ba800c8d8921b2a21f35c7b8506151
generated_at: '2026-11-13T07:38:19+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 31896840c801d0
source_anchor: Fine-tuning improved classification accuracy from 81.5% to 99.6% while
  reducing tokens per query by 85%.
validation: schema, Chinese text, exact source anchor, source version
---

# 在 Amazon Bedrock 中微调 Claude 3 Haiku

文章介绍使用高质量提示—回答对，在 Amazon Bedrock 中定制 Claude 3 Haiku，并通过控制台或 API 测试迭代。官方评论审核示例报告分类准确率从 81.5% 升至 99.6%，每次查询 token 用量减少 85%；另列举客户反馈与预期。原始发布提供文本微调预览和最高 32K 上下文，页面后续更新称该功能于 2024 年 11 月正式开放。

**阅读价值：**为评估领域分类、固定格式输出和客服流程是否适合微调提供案例，并说明训练样本准备与迭代路径。

**证据与限制：**审核示例未在所给文本中交代完整评测设计；客户指标属于企业自报，Thomson Reuters 的微调收益主要是预期，不能推广为普遍效果。

[原文](https://claude.com/resources/articles/fine-tune-claude-3-haiku)

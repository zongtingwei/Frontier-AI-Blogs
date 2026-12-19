---
article_id: 3efc4342b784ee3a0887
source_content_hash: f6da770708c5ecbc57d051e76f104af384acf90bf6db7009aed87f9d88c8f29f
generated_at: '2026-12-19T06:31:49+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f6da770708c5ecbc57d0
source_anchor: achieves an F1 score of 96% (94.04% precision and 98.04% recall)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:31:49+00:00'
  source_content_hash: f6da770708c5ecbc57d051e76f104af384acf90bf6db7009aed87f9d88c8f29f
  reading_scope: full_text
---

# OpenAI Privacy Filter：开源权重 PII 检测与脱敏模型

博客介绍 OpenAI Privacy Filter，一个开源权重的文本个人身份信息（PII）检测与脱敏模型，可在本地运行并对长输入单次前向完成标注。模型为双向 token 分类架构，总参数 1.5B、激活参数 50M，支持最多 128,000 token 上下文，按 private_person、private_email、account_number、secret 等八个类别预测脱敏区间，并用 BIOES 标签解码。在 PII-Masking-300k 基准上官方报告 F1 为 96%，修正标注问题后为 97.43%；少量数据微调可将领域适配 F1 从 54% 提至 96%。

**阅读价值：**开发者可在自有环境中运行或微调该模型，将其嵌入训练、索引、日志和审查流程，在不把数据发往服务器的前提下脱敏邮箱、电话、账号、密码和 API 密钥等敏感信息。

**证据与限制：**官方明确指出该模型不是匿名化工具、合规认证或高风险场景下政策审查的替代品；性能可能因语言、文字、命名习惯和训练分布外领域而变化，短文本中可能漏检或过度脱敏，法律、医疗、金融等高敏感领域仍需人工审查与领域内评估和微调。基准成绩为官方自报结果。

[原文](https://openai.com/index/introducing-openai-privacy-filter)

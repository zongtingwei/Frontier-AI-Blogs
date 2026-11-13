# OpenAI 推出个人信息检测模型 Privacy Filter

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-22

文章介绍开放权重的 Privacy Filter，用于在本地检测和遮盖文本中的个人信息与秘密，采用单次前向计算的双向令牌分类及片段解码，支持八类标签和最长128,000令牌上下文。官方报告其在原始 PII-Masking-300k 基准上的 F1 为96%，在修正标注版本上为97.43%，并以 Apache 2.0 许可发布，支持按领域微调。

### 用途

可作为训练数据、索引、日志和审阅流程中隐私过滤组件的候选，尤其适合希望原始敏感文本留在本地的团队。

### 证据与限制

模型不是完整匿名化工具或合规认证；修正基准由官方评估中发现的标注问题产生，需与原始结果区分。跨语言、领域及模糊上下文可能出现漏检或过度遮盖，高敏感场景仍需专项评测和人工审查。

[原文](https://openai.com/index/introducing-openai-privacy-filter)

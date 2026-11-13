# Graphite 报告借助 Claude 将代码审查反馈加快40倍

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Graphite 以 Claude 构建 AI 代码审查器，将分析拆分为多个步骤，并通过投票、推理和自我检查筛选评论，重点发现客观缺陷及生成修复建议。团队使用500个含合成和真实案例的拉取请求评估模型。企业报告反馈耗时从一小时缩短至90秒，AI 评论好评率为96%，建议采纳率为67%，约五分之一的拉取请求获得可操作反馈。

### 用途

为代码审查工具提供评估与实现参考：建立含已知缺陷的数据集，减少主观噪声，并分别追踪反馈速度、用户评价和建议采纳情况。

### 证据与限制

40倍对应反馈等待时间，不代表完整审查或开发周期同比缩短。好评率、采纳率和评论覆盖率不能替代缺陷召回率或误报率，也不足以独立证明达到人类审查水平。

[原文](https://claude.com/customers/graphite)

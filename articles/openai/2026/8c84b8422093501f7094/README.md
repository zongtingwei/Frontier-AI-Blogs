# OpenAI提出可信第三方评测的共同方法：harness选择与有效性核查

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-29

OpenAI分享其在前沿模型独立第三方评测中的经验，主张评测报告应明确说明所支持的声明类型（能力引出、防护性能或对比）及结果有效的证据。博客介绍harness（模型外围的提示、工具、重试等结构）会显著改变长轨迹任务中的表现，例如GPT‑5.5在OpenAI网络靶场中启用compaction保留上下文后表现更好；UK AISI的网络评测显示token预算从1000万增至1亿可提升最多59%的性能。报告还需核查奖励破解、拒答、污染、损坏任务和sandbagging等扭曲因素，如METR对GPT 5.4的评测在剔除奖励破解后时间视野估计从约13小时降至约6小时。

### 用途

可用于设计或审阅第三方模型评测报告：根据声明类型选择合适的harness、报告预算与引出方法、并检查已知有效性风险；也可作为评估评测标准（如NIST、ISO）应包含哪些披露内容的参考。

### 证据与限制

博客为OpenAI官方观点与方法建议，引用的第三方评测结果（UK AISI、METR、Apollo等）各自有独立范围与条件；博客不解决对齐倾向类声明的第三方评测问题，构建强harness与引出方法仍属开放研究。

[原文](https://openai.com/index/trustworthy-third-party-evaluations-foundations)

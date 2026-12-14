# 基于 Claude 对话估算 AI 生产力提升

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-25

博客介绍 Anthropic 用隐私保护分析系统（Clio）抽样 10 万条 Claude.ai 真实对话，让 Claude 估算任务在有无 AI 协助下所需时间。据其估计，这些任务无 AI 时平均约需 90 分钟，AI 将单任务提速约 80%；按当前模型并假设十年内全面普及推算，美国劳动生产率年增速可提高 1.8%，约为近年增速的两倍。验证显示 Claude 的时间估算在提示变体间相关性 r=0.89–0.93，在 JIRA 软件任务基准上达到 ρ=0.44，略低于开发者自身的 ρ=0.50，且估算偏压缩、高估短任务、低估长任务。

### 用途

可用于了解基于真实对话数据的 AI 生产力量化方法、其验证流程（自一致性测试与外部基准）及宏观经济外推框架（Hulten 定理）；附带的局限分析对评估同类 AI 生产力研究有参考价值。

### 证据与限制

时间估算由 Claude 自报，缺乏真实世界数据验证；未计入用户在对话外审查、修改输出所花时间，估算可能高提效；仅基于 Claude.ai 样本，存在选择偏差；1.8% 的宏观推算假设全面普及且模型能力不变，博客明确说明这不是预测而是基于当前使用模式的探索性估计。

[原文](https://www.anthropic.com/research/estimating-productivity-gains)

# 启用保留推理与压缩两项设置后 GPT-5.6 Sol 在 ARC-AGI-3 得分提升三倍

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-29

OpenAI 发现 GPT-5.6 Sol 在 ARC-AGI-3 基准上仅得 7.8%（GPT-5.5 仅 0.4%），经排查确认问题来自官方评测框架丢弃每次动作后的私有推理，并使用滚动截断丢弃旧动作记录。改用 Responses API 保留推理并用压缩替代滚动截断后，GPT-5.6 Sol 在公开任务集上从 13.3% 升至 38.3%，输出 token 减少约 6 倍。官方博客据此建议 API 开发者保留推理、启用压缩并使用 Responses API。

### 用途

帮助开发者理解评测结果可能受 API 设置与框架设计影响，并提供了在 Responses API 中保留推理、启用压缩以提升智能体长程任务表现的具体做法；评测者可据此判断基准是否匹配真实部署配置。

### 证据与限制

数据为 OpenAI 官方自报结果，适用于其公开任务集上的 GPT-5.6 Sol；得分基于 RHAE 指标，模型不知晓评分方式，博客估计平均人类测试者得分为 48%。结论属于该基准与该模型框架配置下的观察，是否适用于其他任务或模型未经验证。

[原文](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores)

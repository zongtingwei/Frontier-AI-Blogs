---
article_id: 265c6a0134aba9b6d5ff
source_content_hash: ea6dbc74ba8172d44fc96d7c8fa3395fc6cf190029c35ed570895dfd2daba998
generated_at: '2026-12-23T01:39:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ea6dbc74ba8172d44fc9
source_anchor: retained reasoning and compaction—tripled scores and cut output tokens
  by 6x on the public task set
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:25+00:00'
  source_content_hash: ea6dbc74ba8172d44fc96d7c8fa3395fc6cf190029c35ed570895dfd2daba998
  reading_scope: full_text
---

# 启用保留推理与压缩两项设置后 GPT-5.6 Sol 在 ARC-AGI-3 得分提升三倍

OpenAI 发现 GPT-5.6 Sol 在 ARC-AGI-3 基准上仅得 7.8%（GPT-5.5 仅 0.4%），经排查确认问题来自官方评测框架丢弃每次动作后的私有推理，并使用滚动截断丢弃旧动作记录。改用 Responses API 保留推理并用压缩替代滚动截断后，GPT-5.6 Sol 在公开任务集上从 13.3% 升至 38.3%，输出 token 减少约 6 倍。官方博客据此建议 API 开发者保留推理、启用压缩并使用 Responses API。

**阅读价值：**帮助开发者理解评测结果可能受 API 设置与框架设计影响，并提供了在 Responses API 中保留推理、启用压缩以提升智能体长程任务表现的具体做法；评测者可据此判断基准是否匹配真实部署配置。

**证据与限制：**数据为 OpenAI 官方自报结果，适用于其公开任务集上的 GPT-5.6 Sol；得分基于 RHAE 指标，模型不知晓评分方式，博客估计平均人类测试者得分为 48%。结论属于该基准与该模型框架配置下的观察，是否适用于其他任务或模型未经验证。

[原文](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores)

---
article_id: bbc9f70e777a5d3f8d06
source_content_hash: 7231b2bf2a4100eb6b0b6b3082ced9a0491a0cdf25e0c4dc9b097ebdbefff74e
generated_at: '2026-12-19T06:29:41+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 7231b2bf2a4100eb6b0b
source_anchor: Compared to Gemini Hydrogen, Helium delivers stronger performance with
  lower latency and cost.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:41+00:00'
  source_content_hash: 7231b2bf2a4100eb6b0b6b3082ced9a0491a0cdf25e0c4dc9b097ebdbefff74e
  reading_scope: full_text
---

# Gemini Helium 发布：面向高吞吐与代理任务的模型

博客介绍，Gemini Helium 面向高吞吐、并行子代理和复杂日常任务，提供 100 万 token 上下文，输入、输出每百万 token 分别定价 1.50、7.50 美元。官方称其默认思考档以少逾 40% 输出 token 达到 Hydrogen 最高智能分，内部实时代码测试在 medium 档估算成本降低 20%–30%；它在 AutomationBench v1.5 得 52.0%，Artificial Analysis Intelligence Index v5.1 的 xhigh 档得 55，并在不同 harness 的 SWE-sweep 得 9.1% 和 18.9%。当时向 Gemini API、AI Studio、Antigravity、企业及消费者渠道推出；官方安全测试还报告生物红队成功攻击约减至三分之一、15 次提示注入尝试的攻击成功率为 1.3%。

**阅读价值：**为模型选型提供按思考档位区分的公开榜单、内部编码成本与速度指标、长上下文及代理任务结果，同时列出定价、发布渠道和提示注入、防滥用与运行监控信息。

**证据与限制：**大量性能、成本、演示和安全结论来自 Google 内部测试、官方示例或合作伙伴自报，不等同独立生产验证；结果依赖思考档位、harness、任务和对比模型，不保证适用于其他负载。发布范围与订阅资格仅以当时公告为准。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium)

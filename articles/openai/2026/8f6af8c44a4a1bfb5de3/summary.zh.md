---
article_id: 8f6af8c44a4a1bfb5de3
source_content_hash: d538748cb7fd43a76825c8f6283377f9be9f26cb42218ccd91c77a74b04fb6cb
generated_at: '2026-12-25T01:26:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d538748cb7fd43a76825
source_anchor: scoring 5.2 points higher than GPT‑6 Astra at less than a third of
  the cost
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-25T01:26:31+00:00'
  source_content_hash: d538748cb7fd43a76825c8f6283377f9be9f26cb42218ccd91c77a74b04fb6cb
  reading_scope: full_text
---

# GPT-6.2 Astra 与 Sol 发布：面向专业工作的前沿与日常模型

博客介绍 GPT-6.2 Astra（面向复杂专业工作）和 GPT-6.2 Sol（高效日常模型）两款模型。Astra 在 Agents' Last Exam 比 GPT-6 Astra 高 5.2 分且成本不足三分之一，Terminal-Bench-Science 0.1 高 9 个百分点；Harvey LAB-AA v1.1 法律基准上通过率超过 Claude Fable 5.2 的两倍，价格方面输入输出 token 降价 20%、缓存输入降 60%（每百万 token 输入 $8、缓存输入 $0.40、输出 $40）。Sol 在 Cognition FrontierCode 2.0 与 Astra 差距仅 0.5 分、成本约五分之一，保持 GPT-6.1 Sol 的 API 定价。两款模型在网络安全能力上达到 Preparedness Framework 的 Critical 阈值，生物化学能力达 High 阈值；Astra 为首个达到 AI 自我改进 High 阈值的对外发布模型，官方因此加强了部署限制与监控措施。

**阅读价值：**可用于了解两款模型的基准表现、API 定价（Sol 每百万 token 输入 $2/输出 $10）与可用范围（Plus、Pro、Enterprise、Edu 用户及 API）；开发者可参考官方建议——保持 prompt 前缀不变、追加新指令以复用缓存并保留推理上下文；安全团队可关注更严格的网络安全协助限制及 Daybreak 计划的说明。

**证据与限制：**基准分数为 OpenAI 官方或其报告的第三方结果，部分配置禁用了网络安全防护与分类器；Claude Fable 5.2 在 Agents' Last Exam 与 Terminal-Bench-Science 的结果有排除任务或依赖第三方 harness 的注意事项。模型为虚构场景中的产品，专业输出质量（幻灯片、法律文书等）与早期测试者反馈均为官方自述，需结合系统卡核实； cybersecurity 滥用风险降低但也限制了部分合法安全测试流程。

[原文](https://openai.com/index/introducing-gpt-6-2-astra-sol)

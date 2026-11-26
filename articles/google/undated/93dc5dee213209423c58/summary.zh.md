---
article_id: 93dc5dee213209423c58
source_content_hash: 235d1178525213ead5eb00eec8d6198aedfa44deab5ca5802a160c574ad015f8
generated_at: '2026-11-26T01:46:55+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 235d1178525213ead5eb
source_anchor: Gemini 4 Neon showed an increase in general capability under our MCC
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-26T01:46:55+00:00'
  source_content_hash: 235d1178525213ead5eb00eec8d6198aedfa44deab5ca5802a160c574ad015f8
  reading_scope: full_text
---

# Gemini 4 Neon 模型卡：复杂编码与企业级工作流模型的技术报告

报告介绍 Gemini 4 Neon，一个由 Gemini 4 Carbon 适配而来、面向复杂编码、分析推理和生产级企业工作流的模型，定位介于 Carbon（长周期复杂项目）与 Hydrogen（快速日常执行）之间，主打在高频复杂工作流中更快、更省成本地提供前沿级推理。模型支持文本、图像、音频、视频输入，输入输出合计上下文窗口最高 1M token，默认同步输出 64K，可通过后台长解码扩展到 1M。模型通过 Gemini app、Gemini API、Google AI Studio、Gemini for business 和 Google Antigravity 分发，访问随渠道和订阅等级而异。安全方面，自动化评测显示与 Hydrogen 相比文本安全差异 0.00pp、多语言安全 -0.40pp、图像到文本安全 +1.90pp、拒绝语气 +1.25pp、无理由拒绝 -3.00pp（越低越好）。依据 Frontier Safety Framework（2026 年 4 月）的 MCC 评估显示其相对 Gemini 4 Argon 有一般能力提升但低于 MCC 阈值，故 CBRN、网络安全、有害操纵、失控等风险域的 T/CCL 判定沿用 Argon 结果。知识截止为 2026 年 3 月。

**阅读价值：**用于了解该模型的适配来源、上下文与输出规格、分发渠道、自动化安全评测对比结果，以及 MCC 评估后的风险判定与缓解措施（预训练数据过滤、后训练对齐、系统级安全过滤、CBRN 与网络安全强化防护）。适合在企业选型或合规审查中查阅官方边界信息。

**证据与限制：**报告未给出具体基准分数表内容，仅注明结果截至 2026 年 11 月并指向外部评测方法页面；安全评测均为自动化评测而非人工评估或红队测试；训练数据、架构、硬件与软件细节均指向 Carbon 模型卡；MCC 评估以 Argon 为参照，关键能力评估全套未执行；模型可能出现幻觉等一般性局限，部分领域知识可能更旧。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf)

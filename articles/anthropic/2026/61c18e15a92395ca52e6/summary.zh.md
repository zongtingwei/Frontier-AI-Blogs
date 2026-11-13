---
article_id: 61c18e15a92395ca52e6
source_content_hash: 326d5610eaafff06d46a38d91ca4335da1e34ccf6da106734bb071b6955064ec
generated_at: '2026-11-13T15:01:24+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: 326d5610eaafff06d46a
source_anchor: We took a random sample of 998,481 tool calls from our public API between
  January 19,
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:24+00:00'
  source_content_hash: 326d5610eaafff06d46a38d91ca4335da1e34ccf6da106734bb071b6955064ec
---

# AI智能体自主性测量报告附录：分类方法与人工验证

报告补充了“Measuring AI agent autonomy in practice”的抽样、提示词和验证细节。公共API分析随机抽取2026年1月19日至2月2日的998,481次工具调用，使用claude-sonnet-4-5-20250929、温度0.2，对目标复杂度、环境、影响、人类参与、自主性、可逆性、风险、 safeguards及架构等维度分类。200个不同工具调用的1,400项内部人工复核中，风险、自主性和目标领域准确率均为99.0%，人类参与为77.5%，目标复杂度为88.0%；复杂度仅作比较指标。Claude Code另各抽样50万次中断、用户提问和会话；201场员工会话复核显示停止原因一致率97.5%（195/200），目标复杂度为98.5%。其余时长、自动批准和中断率来自遥测，部分内部分析方法未公开。

**阅读价值：**可用于复现或审查智能体遥测分类口径，设计自主性、风险与人工监督标注流程，并依据分维度验证结果判断哪些指标适合定量报告、哪些只适合比较。

**证据与限制：**样本排除零日保留及不允许聚合分析的客户，不能代表全部部署。工具调用验证未独立建立金标签，且偏向软件工程、低风险和已有明确 safeguards 的内部数据；人类参与存在高估，高置信度不等于分类正确。Claude Code少见停止类别样本较少，部分内部指标未披露计算细节。

[原文](https://www-cdn.anthropic.com/files/4zrzovbb/website/55e4d2de6eb39b3a9259c3f74843f86b1a12e265.pdf)

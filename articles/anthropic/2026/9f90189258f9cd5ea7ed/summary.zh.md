---
article_id: 9f90189258f9cd5ea7ed
source_content_hash: 711a41a799f12e3ed1c3754f6151f8854e0c95bddf277567ba4c61405f84ec7f
generated_at: '2026-11-13T06:24:30+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 22e813c50a24c2
source_anchor: We analyzed millions of human-agent interactions across both Claude
  Code and our public API
validation: schema, Chinese text, exact source anchor, source version
---

# 衡量 AI 智能体在实际使用中的自主性

研究分析 Claude Code 与公共 API 的数百万次交互，观察实际自主运行、人工监督和工具调用风险。官方报告，Claude Code 第99.9百分位单轮时长在三个月内由不足25分钟增至超过45分钟，而中位数约45秒；经验丰富的用户更常自动批准，也更常主动打断。API 中多数调用被判为低风险且可逆，软件工程约占一半；作者据此建议加强部署后监测及用户介入机制。

**阅读价值：**为设计智能体监测提供指标参考，包括单轮时长、自动批准、主动澄清和人工打断，并提示监督应关注能否有效介入，而不只统计审批次数。

**证据与限制：**数据仅来自 Anthropic，分类由 Claude 推断；API 分析单位是单次工具调用，无法重建完整流程或可靠区分生产与评测。运行时长只是自主性代理指标，观察关联不证明模型升级或用户经验的因果作用。

[原文](https://www.anthropic.com/research/measuring-agent-autonomy)

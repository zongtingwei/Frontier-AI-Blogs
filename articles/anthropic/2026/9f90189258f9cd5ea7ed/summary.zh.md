---
article_id: 9f90189258f9cd5ea7ed
source_content_hash: 2f45ae79af68cb582a2b75b77f09bcee8838d4fd9af90a602ecb44b442e2930d
generated_at: '2026-12-14T12:40:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2f45ae79af68cb582a2b
source_anchor: We analyzed millions of human-agent interactions across both Claude
  Code and our public API
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:40:42+00:00'
  source_content_hash: 2f45ae79af68cb582a2b75b77f09bcee8838d4fd9af90a602ecb44b442e2930d
  reading_scope: full_text
---

# Anthropic 实测 AI agent 实际运行中的自主性水平

Anthropic 基于隐私保护工具 Clio，分析了 Claude Code 会话与公共 API 中数百万次人机交互，衡量用户实际授予 agent 的自主程度与风险。结果显示：Claude Code 最长会话（99.9 分位）单轮时长在三个月内从不到 25 分钟升至超过 45 分钟，且在模型版本更替间平滑增长，提示存在“部署余量”；老用户全自动批准比例从约 20% 升至 40% 以上，同时中断率也上升，转向“事后监控+按需介入”的监督模式；在最复杂任务上 Claude Code 主动暂停请求澄清的频率超过人类中断频率。公共 API 上软件工程占近 50% 的 agentic 流量，多数操作风险低且可逆，仅 0.8% 疑似不可逆。

**阅读价值：**为了解 agent 在真实部署中的自主性、用户监督方式演变和风险分布提供实证数据；其方法论（以工具调用为分析单位、区分 API 广度与 Claude Code 深度）可为设计部署后监测和用户监督功能提供参考；对监管者讨论审批式要求是否合适的权衡也有参考价值。

**证据与限制：**数据仅来自单一厂商（Anthropic），结论未必适用于其他模型的 agent；公共 API 只能孤立分析单个工具调用、无法重构完整会话，Claude Code 数据则局限于以软件工程为主的一款产品；风险与自主性评分由 Claude 自动分类生成，因隐私约束无法人工核查，且无法区分生产操作与评测/红队行为（部分最高风险簇疑为安全评测）；分析仅覆盖 2025 年底至 2026 年初的时间窗口，且按工具调用抽样会使多步骤部署被过度代表。

[原文](https://www.anthropic.com/research/measuring-agent-autonomy)

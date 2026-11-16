---
article_id: 9f90189258f9cd5ea7ed
source_content_hash: 8999fca6058cdfe5e2d2c8dd8a7402dd12c4bb4604311ab4005c5e1ff1c6a4fd
generated_at: '2026-11-16T06:33:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8999fca6058cdfe5e2d2
source_anchor: the length of time Claude Code works before stopping has nearly doubled
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:33:02+00:00'
  source_content_hash: 8999fca6058cdfe5e2d2c8dd8a7402dd12c4bb4604311ab4005c5e1ff1c6a4fd
  reading_scope: full_text
---

# Anthropic 实证测量 AI agent 实际运行中的自主性

Anthropic 用隐私保护分析工具研究了 Claude Code 和公开 API 上数百万次人机交互。2025年10月至2026年1月，Claude Code 单回合时长的99.9百分位从不足25分钟增至45分钟以上，且增长在各模型发布间平滑，暗示存在部署余量（模型能力超出实际被授予的自主性）。经验丰富的用户自动批准比例从约20%升至40%以上，同时中断率也从5%升至约9%；在最复杂任务上，Claude Code 主动暂停请求澄清的频率超过人类中断频率的两倍。公开 API 上80%的工具调用来自看似具备至少一种安全防护的 agent，73%看似有某种人类参与，仅0.8%看似不可逆；软件工程占工具调用近50%。

**阅读价值：**了解 agent 自主性、用户监督策略随经验的演变，以及真实部署中的风险分布；对模型开发者（部署后监控、训练模型识别自身不确定性）、产品开发者（设计支持用户监督的机制）和政策制定者（避免强制逐项批准等特定交互模式）有直接参考价值。

**证据与限制：**数据仅来自 Anthropic 一家模型提供商；公开 API 只能孤立分析单个工具调用，无法还原完整会话；Claude Code 数据以软件工程为主，可能不适用于其他领域；分类由 Claude 自动生成并基于可见上下文推断，受隐私限制无法人工核验，无法区分生产操作与评估/红队演练（多个最高风险聚类疑似为安全评估）；分析仅覆盖2025年末至2026年初的时间窗口。

[原文](https://www.anthropic.com/research/measuring-agent-autonomy)

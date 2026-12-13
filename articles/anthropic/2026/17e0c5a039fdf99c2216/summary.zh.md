---
article_id: 17e0c5a039fdf99c2216
source_content_hash: dfe952ff5f9b0b4e290e4266cedc687c8f74912100d87b29e9607aae9e912ae7
generated_at: '2026-12-13T12:35:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: dfe952ff5f9b0b4e290e
source_anchor: Claude Opus 4.7—operating without human assistance—was about 20 times
  faster than the fastest human team
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:03+00:00'
  source_content_hash: dfe952ff5f9b0b4e290e4266cedc687c8f74912100d87b29e9607aae9e912ae7
  reading_scope: full_text
---

# Project Fetch 第二阶段：Claude Opus 4.7 无需人类辅助操控机器狗

Anthropic 复测 2025 年 8 月的 Project Fetch 实验，让 Claude Opus 4.7 在 Claude Code 中以最大 effort 独立完成连接机器狗传感器、检测沙滩球等任务。对人类队伍均完成过的四个任务，Opus 4.7 平均耗时 9 分 35 秒，比无 Claude 队伍快约 37.7 倍、比当年有 Claude 辅助的队伍快约 18.9 倍，且代码量仅约 1,045 行。但模型仍无法精确自主取回沙滩球，也未涉及底层执行器控制等更难的机器人问题。

**阅读价值：**了解当时 Claude 模型在真实机器人操控任务上的实测速度、代码量与可靠性数据，以及其失败场景（闭环精细控制），可用于评估 LLM 在物理世界任务中的能力边界。

**证据与限制：**实验仅 three trials、样本极小，任务限于官方设定的机器狗子集，未评估底层控制策略开发；结论为当时单一厂商单次实验观察，不构成机器人能力的普遍证明，作者也指出未解决机器人学问题。

[原文](https://www.anthropic.com/research/project-fetch-phase-two)

---
article_id: f1361d3c6ec6c88c2248
source_content_hash: 247749bb4d8148b2b2707bc2b1674a3211fdb3ae6e930ee0d962bbad2c7509d5
generated_at: '2026-11-13T07:56:15+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 5099e37d2c1e82
source_anchor: Across all tasks and models, the longer models spend reasoning and
  taking actions,
validation: schema, Chinese text, exact source anchor, source version
---

# AI 的混乱失误：失配如何随模型智能与任务复杂度变化？

研究用偏差—方差分解区分系统性错误与不一致错误，在推理、编程、安全评测及合成优化任务中，发现推理或行动序列越长，错误中方差所占比例越高。模型能力增强通常降低总体错误，但不保证剩余错误更一致；模型自发延长推理与主动提高推理预算的表现也不同。作者据此建议同时关注长任务中的不可靠行为，以及训练目标设定和奖励投机风险。

**阅读价值：**为安全评测提供区分错误频率与错误组成的分析框架，可用于研究长程代理的稳定性，并比较多次采样聚合的作用。

**证据与限制：**分解依赖明确答案、单元测试或目标函数，难以直接衡量开放目标与隐藏意图；当前实验不能证明未来强大 AI 不会系统性追求错误目标。

[原文](https://alignment.anthropic.com/2026/hot-mess-of-ai)

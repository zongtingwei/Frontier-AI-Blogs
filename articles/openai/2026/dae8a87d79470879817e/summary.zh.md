---
article_id: dae8a87d79470879817e
source_content_hash: 889d88998520e46618c1e52b66036e6e24d82959062a3940ffd8b5d9ce8f251d
generated_at: '2026-11-13T06:31:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 4cd003dc1bcb2d
source_anchor: First, skill descriptions should be as short as possible while making
  it clear
validation: schema, Chinese text, exact source anchor, source version
---

# 重新审视 GPT-6 Astra 的技能与提示词设计

文章建议针对 GPT-6 Astra 重新审查技能、AGENTS.md 与任务提示，减少旧模型时代积累的过度约束。具体做法包括缩短技能描述、明确触发条件、按需加载支持文档，并按任务需要读取仓库资料。作者还建议明确安全工作流的授权范围和完成标准，避免重复测试或过早停下来请求审阅，同时考虑共享技能可能服务于不同模型。

**阅读价值：**提供一套审查智能体指令的实用思路，可用于定位技能误触发、上下文浪费和任务提前结束等问题。

**证据与限制：**属于面向特定模型的实践建议，未提供受控对比实验或量化收益；关于模型判断力与自主性的表述是官方评价，不能替代具体任务的权限设计。

[原文](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)

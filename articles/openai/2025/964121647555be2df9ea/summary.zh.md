---
article_id: 964121647555be2df9ea
source_content_hash: ddef7c057e3cf14ac3aed8088a208438773952bc9c127e8b13590646b4f61f9c
generated_at: '2026-11-13T07:25:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0d7fae93dfdeea
source_anchor: We’re introducing new features in our API to give developers more control
  over model responses.
validation: schema, Chinese text, exact source anchor, source version
---

# 面向开发者推出 GPT‑5：编程、智能体与 API 控制

文章介绍当时在 API 发布的 GPT‑5、mini 和 nano，强调代码修改、连续与并行工具调用、指令遵循及长上下文检索能力。官方报告 GPT‑5 在 SWE-bench Verified 得分74.9%、Aider polyglot 得分88%，并新增回答详略控制、minimal 推理档位，以及支持纯文本和语法约束的自定义工具。文章还区分 API 推理模型与 ChatGPT 内的非推理模型，并给出上下文限制和价格。

**阅读价值：**适合开发者参考模型分档、推理耗时和回答长度控制，设计代码智能体及工具接口，并依据具体任务评测选择性能与成本组合。

**证据与限制：**SWE-bench 成绩排除了500题中的23题，前端偏好来自内部测试，客户反馈也不是独立验证；基准使用的推理和工具条件不同，不能直接推导生产可靠性或当前 API 状态。

[原文](https://openai.com/index/introducing-gpt-5-for-developers)

---
article_id: 1d7badf5342ce1caa8f2
source_content_hash: 65e3452f44bbe0ae151a7b8ec5188cea72a53da776855c92b4baab7f4d4ee756
generated_at: '2026-11-16T08:43:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 65e3452f44bbe0ae151a
source_anchor: On 19 established benchmarks, it demonstrates performance comparable
  to leading models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:24+00:00'
  source_content_hash: 65e3452f44bbe0ae151a7b8ec5188cea72a53da776855c92b4baab7f4d4ee756
  reading_scope: full_text
---

# Qwen3-Max-Thinking 发布：自适应工具调用与测试时扩展

Qwen 团队介绍旗舰推理模型 Qwen3-Max-Thinking，通过扩大参数规模并用强化学习训练，在 19 个基准上与 GPT-5.2-Thinking、Claude-Opus-4.5、Gemini 3 Pro 表现相当。两项增强：一是模型在对话中自主调用 Search、Memory 和 Code Interpreter；二是基于经验累积的多轮测试时扩展策略，在限制并行轨迹数 N 的同时以“take-experience”机制提炼历史轮次要点做迭代自反思，在相近 token 消耗下超过标准并行采样，如 GPQA 90.3→92.8、LiveCodeBench v6 88.0→91.4、HLE（带工具）55.8→58.3。模型已在 Qwen Chat 可用，API（qwen3-max-2026-01-23）兼容 OpenAI 与 Anthropic 协议，可接入 Claude Code。

**阅读价值：**了解该模型在各能力维度的基准得分与测试时扩展策略细节；开发者可参照博客中的 Python 与 Claude Code 配置示例，通过阿里云 Model Studio 接入使用。

**证据与限制：**数据为官方自报评测结果，部分基准有特殊设置（如 HLE 仅用文本子集、屏蔽相关网站，Arena-Hard v2 由 GPT-4.1 评胜率），与其他模型的对比未必完全公平；博客介绍当时的功能与可用渠道，不代表现状。

[原文](https://qwen.ai/blog?id=qwen3-max-thinking)

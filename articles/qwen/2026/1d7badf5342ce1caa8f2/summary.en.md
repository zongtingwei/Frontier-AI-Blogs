---
article_id: 1d7badf5342ce1caa8f2
source_content_hash: 65e3452f44bbe0ae151a7b8ec5188cea72a53da776855c92b4baab7f4d4ee756
source_summary_hash: 38e8d108d582d547533c710187589bcb46c23dba157471827f0fc6079f7df4fe
generated_at: '2026-11-16T08:45:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: On 19 established benchmarks, it demonstrates performance comparable
  to leading models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:45+00:00'
  input_hash: c369d6950adad580e461158d37f0df162fcd3067a00787f38aeb748ee3969e62
---

# Pushing Qwen3-Max-Thinking Beyond its Limits

The Qwen team introduces its flagship reasoning model Qwen3-Max-Thinking, scaled up in parameters and trained with reinforcement learning, matching GPT-5.2-Thinking, Claude-Opus-4.5, and Gemini 3 Pro across 19 benchmarks. Two key enhancements: autonomous tool calling (Search, Memory, Code Interpreter) during conversations, and a multi-turn test-time scaling strategy that condenses key points from prior rounds via a 'take-experience' mechanism for iterative self-reflection, outperforming standard parallel sampling at similar token cost (GPQA 90.3→92.8, LiveCodeBench v6 88.0→91.4, HLE with tools 55.8→58.3). The model is available in Qwen Chat and via API (qwen3-max-2026-01-23), which supports both OpenAI and Anthropic protocols and can be used with Claude Code.

## Practical use

Readers get benchmark scores across capability dimensions and details of the test-time scaling strategy; developers can follow the blog's Python and Claude Code configuration examples to access the model through Alibaba Cloud Model Studio.

## Evidence and limitations

All data are officially self-reported evaluations with special settings on some benchmarks (e.g., HLE used only the text subset with relevant websites blocked; Arena-Hard v2 win rates judged by GPT-4.1), so comparisons with other models may not be fully fair. The post reflects features and availability at publication time and may not represent the current state.

[Source](https://qwen.ai/blog?id=qwen3-max-thinking)

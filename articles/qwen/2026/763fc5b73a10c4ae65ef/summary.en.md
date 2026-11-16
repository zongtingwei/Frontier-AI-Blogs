---
article_id: 763fc5b73a10c4ae65ef
source_content_hash: b2a025918ba761cebc6bbe5e83c8560a4152d14fcd34c71df947fdcaa2a31dda
source_summary_hash: 27a792233a626ef041e6bb3f9d8031632bfba7531e41c7e0165519d8edefe6c7
generated_at: '2026-11-16T08:45:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a sparse yet remarkably capable mixture-of-experts (MoE) model with
  35 billion total parameters
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:46+00:00'
  input_hash: e51507fb1d8940a63ab1f29ca4a10a27bcaa09d890ae0fe38bbcc485443c9dea
---

# Qwen3.6-35B-A3B: Agentic Coding Power, Now Open to All

The blog covers the open-source release of Qwen3.6-35B-A3B, a sparse MoE model with 35B total parameters and only 3B activated per token. Official evaluations report 73.4 on SWE-bench Verified and 51.5 on Terminal-Bench 2.0, exceeding the prior Qwen3.5-35B-A3B and approaching the dense Qwen3.5-27B, with vision-language benchmarks mostly comparable to Claude Sonnet 4.5 and a RefCOCO score of 92.0. The model supports thinking and non-thinking modes and is available via Qwen Studio, the Alibaba Cloud Model Studio API (qwen3.6-flash), or Hugging Face and ModelScope weights, and works with coding assistants including OpenClaw, Qwen Code, and Claude Code.

## Practical use

Useful for learning the open-source model's size, benchmark scores, and access options; the post includes OpenAI- and Anthropic-compatible API example code plus configuration steps for OpenClaw, Qwen Code, and Claude Code, directly applicable to self-hosting or terminal agent coding setups.

## Evidence and limitations

Performance figures are officially self-reported, partly using internal benchmarks (e.g., QwenClawBench, QwenWebBench) with self-chosen evaluation frameworks and judge models, and some SWE-bench Pro tasks were revised, so results may not match third-party reproduction; evaluations compare model capability and do not reflect real-project outcomes.

[Source](https://qwen.ai/blog?id=qwen3.6-35b-a3b)

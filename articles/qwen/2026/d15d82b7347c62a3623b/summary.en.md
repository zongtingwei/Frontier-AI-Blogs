---
article_id: d15d82b7347c62a3623b
source_content_hash: acc354492b6c160a97573bc1b03073dac8602b0c41a1e7b889056e90fa2c7efb
source_summary_hash: bbcb82894980db1529be96deed4d655619c3b0d16ec36ce9f714fc951fadb8a9
generated_at: '2026-11-16T08:45:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: surpassing the previous-generation open-source flagship Qwen3.5-397B-A17B
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:45+00:00'
  input_hash: 36ce339fbd9615dcb4d6ac8d476848f8c2d27de693073cc36c05e317cd955b43
---

# Qwen3.6-27B: Flagship-Level Coding in a 27B Dense Model

Qwen3.6-27B is a 27B-parameter open-source dense multimodal model supporting thinking and non-thinking modes and processing images and video. Vendor-reported benchmarks show it surpassing the previous-generation open-source flagship Qwen3.5-397B-A17B (397B total/17B activated MoE) on major agentic coding benchmarks: SWE-bench Verified 77.2 vs 76.2, Terminal-Bench 2.0 59.3 vs 52.5, SkillsBench 48.2 vs 30.0, plus GPQA Diamond at 87.8. Weights are available on Hugging Face and ModelScope, compatible with OpenClaw, Qwen Code, and Claude Code, with the Alibaba Cloud Model Studio API said to be coming soon.

## Practical use

Lets developers self-host a high-performing coding model at a widely deployable 27B dense scale; benchmark tables allow comparison against dense and MoE baselines and closed models such as Claude 4.5 Opus, and configuration examples ease integration with third-party coding assistants.

## Evidence and limitations

Performance figures are officially self-reported, with some benchmarks using internal scaffolding or corrected private test sets (e.g., SWE-bench Pro evaluated after correcting tasks), so results may not be directly comparable to public leaderboards; some vision benchmarks lack baseline scores; API availability depends on subsequent official releases.

[Source](https://qwen.ai/blog?id=qwen3.6-27b)

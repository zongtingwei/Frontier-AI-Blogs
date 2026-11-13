---
article_id: 964121647555be2df9ea
source_content_hash: ddef7c057e3cf14ac3aed8088a208438773952bc9c127e8b13590646b4f61f9c
source_summary_hash: f9286192ac229196e95b75251aff7a8760791e2b9f0686a0466c4f8929867d55
generated_at: '2026-11-13T10:49:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’re introducing new features in our API to give developers more control
  over model responses.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:00+00:00'
  input_hash: d27625dc401856f79a90688c920f36126dc9c373fd360c45f232b152f3b1d937
---

# Introducing GPT-5 for developers

The article introduces GPT-5, mini, and nano released at the time in the API, emphasizing code modification, sequential and parallel tool calling, instruction following, and long-context retrieval. OpenAI reported GPT-5 scoring 74.9% on SWE-bench Verified and 88% on Aider polyglot, and added response verbosity control, a minimal reasoning tier, and custom tools supporting free text and grammar constraints. The article distinguishes API reasoning models from non-reasoning models inside ChatGPT, and gives context limits and pricing.

## Practical use

Useful for developers weighing model tiers, reasoning latency, and response length control, designing coding agents and tool interfaces, and benchmarking performance-cost tradeoffs for specific tasks.

## Evidence and limitations

The SWE-bench result excluded 23 of 500 problems, frontend preference came from internal testing, and customer feedback was not independently verified; benchmarks used different reasoning and tool settings, so they cannot directly predict production reliability or current API state.

[Source](https://openai.com/index/introducing-gpt-5-for-developers)

---
article_id: 402e4cf4a0dd101e5edb
source_content_hash: f4a556dd1155c7ad80f3a6f66cad89b139c420fb9a98195326906f0b02a4711e
source_summary_hash: c502a4b50076ba95503332b61e6137a70f066c2fcfae4e12b66d702ac70f4ed1
generated_at: '2026-12-19T06:35:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: On the Big Bench Audio eval measuring reasoning capabilities, `gpt-realtime`
  scores 82.8%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:09+00:00'
  input_hash: fcff73de448a428105b25e18091cf0cc7deae2ae2885d210a1899b973c1ab0db
---

# Introducing gpt-realtime and Realtime API updates for production voice agents

The blog announces the general availability of the gpt-realtime speech-to-speech model and Realtime API updates, adding support for remote MCP servers, image input, and SIP phone access. OpenAI reports improvements over the December 2024 model on Big Bench Audio (82.8% vs 65.6%), MultiChallenge (30.5% vs 20.6%), and ComplexFuncBench (66.5% vs 49.7%), plus two new voices (Marin and Cedar) and pricing 20% lower than gpt-4o-realtime-preview ($32/1M audio input tokens, $64/1M output tokens, $0.40 cached input).

## Practical use

Readers learn about capability changes for production voice agents, evaluation figures, and integration options such as MCP, image input, SIP, and reusable prompts. For long sessions, token limits can be set and multi-turn conversations truncated to reduce cost.

## Evidence and limitations

The evaluation scores are OpenAI's internal results, with MultiChallenge and ComplexFuncBench converted from text tasks to audio versions by the vendor. The data is self-reported and not independently verified.

[Source](https://openai.com/index/introducing-gpt-realtime)

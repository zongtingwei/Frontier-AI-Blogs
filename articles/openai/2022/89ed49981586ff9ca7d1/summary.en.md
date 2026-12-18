---
article_id: 89ed49981586ff9ca7d1
source_content_hash: 623ec991c3e91995d0ac3faa1418bb18e81a3a709af4501e4504cfcfd3169815
source_summary_hash: 9867a4d9835a2c39b773861d4d96e621c7f36711ddd2df94422fb6956ef4a1a8
generated_at: '2026-12-18T01:59:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a new state-of-the-art (41.2% vs 29.3%) on the miniF2F
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:33+00:00'
  input_hash: 464d4a8bfc21d763d12626e5009be5229fcd4926fa50674ba35e6cf234d08bc2
---

# Solving (some) formal math olympiad problems

This post describes OpenAI's neural theorem prover for Lean, which uses statement curriculum learning: manually collecting statements of varying difficulty (without requiring existing proofs), iteratively searching for new proofs and retraining the model over 8 iterations. The prover set a new miniF2F benchmark record of 41.2% (previous 29.3%) and closes some AMC12 and AIME problems plus 2 problems adapted from the IMO.

## Practical use

Useful for understanding how language-model sampling policies handle the unbounded action space of formal mathematics and how auxiliary-statement curricula can substitute for self-play, with relevance to automated theorem proving and curriculum learning research.

## Evidence and limitations

Results are limited to miniF2F and some high-school competition problems; the post acknowledges a large gap to top students, with hard problems solved only occasionally rather than reliably. Findings reflect the time of reporting and do not necessarily represent current system capabilities.

[Source](https://openai.com/index/formal-math)

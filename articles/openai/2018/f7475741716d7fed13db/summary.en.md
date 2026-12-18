---
article_id: f7475741716d7fed13db
source_content_hash: acaf8abe948f91c4fdd92001ac113bf8eb4b601f5b43126e192e0d9377206112
source_summary_hash: 6e73b2d30f2c86e4e7ba1e9829e18873bd8e0496b4d25600c1cc0d78c8cb34db
generated_at: '2026-12-18T02:48:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: won a best-of-three against a team of 99.95th percentile Dota players
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:50+00:00'
  input_hash: f13a3fdbce1de579fad3b803d97c956e6643e7c57c3bb3eecaa79ce6e5459cf8
---

# OpenAI Five Benchmark: Results

OpenAI Five won a best-of-three 2:1 against a team of Blitz, Cap, Fogged, Merlini, and MoonMeander (four ex-professional Dota players at the 99.95th percentile), streamed live to about 100,000 concurrent viewers. It won game one with a predicted 95% win rate in 21:37 and game two at 76.2% in 24:53; in game three the audience chose a counter lineup, and after an opening win-rate prediction of 2.9% (peaking at 17% mid-game), Five lost at 35:47. The event also included its public debut beating an audience volunteer team within 14 minutes, an auto drafting capability built in about a week using tree search over win-rate outputs, and details of training: continuous training across six system revisions since June 9, surgery tools to map old parameters to new architectures (e.g., splitting a shared action head for movement and warding into two identically-initialized clones to fix warding biasing toward movement), a published network architecture diagram, estimated compute per Dota system, and model prediction outputs like future hero positions, last hits, and towers. OpenAI said it planned to play professional teams at The International later that month.

## Practical use

Shows a concrete method for evaluating arbitrary lineups via win-rate prediction outputs and tree-search drafting across 11 million matchups, plus a tool-based approach for migrating parameters across architectures. Useful for researchers in multi-agent RL training engineering and interpretable model output design.

## Evidence and limitations

Results come from a single exhibition match against a non-active top-tier professional lineup; win rates and compute estimates are OpenAI's self-reported figures. The blog describes the situation at the time, and the future match plans were not confirmed in detail in the post.

[Source](https://openai.com/index/openai-five-benchmark-results)

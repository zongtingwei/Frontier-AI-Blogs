---
article_id: 7339e10bcdac8587fe3c
source_content_hash: 0613155a552615374abf54662261f6fea94b38f783e70152a792c68ab5bdd98e
source_summary_hash: b04de75828f05793977723a44947451e7124166c69c26224a4d172f0b4e1546b
generated_at: '2026-12-31T05:27:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: memory recall misses dropped by 30% (based on in-product frustration
  signals), and next-day user retention rose more than 20%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:52+00:00'
  input_hash: 610341418d6557e71e9b20371c3e415b647002127b21e0e7c4ecda986a99bd7b
---

# How Tolan builds voice-first AI with GPT-5.1

Portola's voice AI app Tolan lets users have open-ended voice conversations with personalized animated characters. To handle the immediacy and topic shifts of voice chat, Tolan rebuilds its context window from scratch each turn, incorporating message summaries, character cards, vector-retrieved memories, and tone signals. Memories are embedded with text-embedding-3-large and stored in Turbopuffer for sub-50ms retrieval, with nightly compression of low-value memories and conflict resolution. The team reports that switching to GPT-5.1 cut voice response startup time by more than 0.7 seconds, reduced memory recall misses by 30% (measured via in-product frustration signals), and raised next-day retention by more than 20% after launching the GPT-5.1-driven character.

## Practical use

Shows concrete architecture patterns for voice-first agents: per-turn context rebuilding, vector-based memory retrieval, nightly memory compression, and dynamic personality/tone control—useful references for building low-latency voice AI with long-conversation consistency.

## Evidence and limitations

The efficiency and retention figures are team self-reported, and the recall improvement is based on in-product frustration signals rather than independent evaluation. Publication timing, ratings, and user scale reflect the blog at the time and may have changed since.

[Source](https://openai.com/index/tolan)

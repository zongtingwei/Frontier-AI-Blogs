---
article_id: 7339e10bcdac8587fe3c
source_content_hash: b9b02850c28e027c5c5577ed4bcb68ccdb397715f17ead24ade0ff1ad1a3a7be
source_summary_hash: 066ba76aa5da2b4088595d50a798b0a5d07453bcccc8eae74679693f59acee9f
generated_at: '2026-11-13T10:49:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each context reconstruction pulls in a summary of recent messages,
  a persona card, vector-retrieved memories
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: c77367d86fda404b4f78a693934ed3ed6c9f2a46ed040a610c11cb25e69ca6ed
---

# How Tolan builds voice-first AI with GPT-5.1

After integrating GPT-5.1 and the Responses API, Tolan cut voice startup time by more than 0.7 seconds and rebuilds context each turn from recent conversation, persona settings, retrieved memories, and tone signals. Its memory system combines vector retrieval with nightly compaction, removing redundant information and resolving contradictions to support topic changes and persona consistency. The team reports a 30% drop in memory recall misses based on in-product frustration signal statistics, and over 20% improvement in next-day retention after the new persona launch.

## Practical use

Offers a reference for context and memory engineering in low-latency voice products, showing how per-turn context rebuilding, fast retrieval, periodic compaction, and separate tone control combine.

## Evidence and limitations

The latency and retention improvements are team self-reported, with no controlled experiments or sample details disclosed. Memory misses used product signals as a proxy metric, retention changes cannot be attributed solely to the model upgrade, and no mental health outcomes are implied.

[Source](https://openai.com/index/tolan)

---
article_id: 4a0e0cde48f1cda8ea4d
source_content_hash: 2129af040d83f46ce802d09efaaf8ccb1bc995a27dcc91ebf49661046024bbba
source_summary_hash: bb10299d7ee3b1643f093b2574bb1b55cadbc492343f2a4e60f025c7a5be8671
generated_at: '2026-12-13T12:42:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: three infrastructure bugs intermittently degraded Claude's response
  quality
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:13+00:00'
  input_hash: f1ed50bfd43105878e0e02a7bad226c57e412df20479450f656231cf0ec7bb1e
---

# A postmortem of three recent issues

Anthropic's official postmortem of three intermittent infrastructure bugs from August to early September that degraded Claude's response quality. First, from August 5, some Sonnet 4 requests were misrouted to 1M-token-context servers, affecting 16% of Sonnet 4 requests at the August 31 peak. Second, an August 25 TPU deployment configuration error corrupted outputs (occasional Thai or Chinese characters in English responses); third, an XLA:TPU compiler bug in approximate top-k, confirmed to affect Haiku 3.5. Anthropic states it never reduces model quality due to demand, time of day, or server load, and explains when each bug was fixed (e.g., the routing fix deployed September 4) and why detection was difficult.

## Practical use

Offers real-world failure cases in routing, sampling, and compiler layers when serving models at scale across AWS Trainium, NVIDIA GPUs, and Google TPUs, plus technical detail on XLA precision mismatch and approximate top-k—useful for operations design, evaluation infrastructure, and debugging.

## Evidence and limitations

This is an official retrospective; timelines, impact percentages, and affected-model scope are Anthropic self-reported. The compiler bug was not reproduced on Sonnet 4 or Opus 3 (rollback was preventive), impact varied considerably across platforms (Amazon Bedrock, Vertex AI), and it describes historical events, not the current state.

[Source](https://www.anthropic.com/research/a-postmortem-of-three-recent-issues)

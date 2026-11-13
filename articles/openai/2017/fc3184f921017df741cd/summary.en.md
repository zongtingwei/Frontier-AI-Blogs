---
article_id: fc3184f921017df741cd
source_content_hash: c2a4cea99cd3c2ac42d9b4e348dcde835baa7b469892d820e6708b5eac02732b
source_summary_hash: f80e91c30aadf498d4ece4274d69d2e61385cd7c4f30f556f353711833897173
generated_at: '2026-11-13T10:56:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We use discrete communication actions (messages formed of separate,
  word-like symbols) sent over a differentiable communication channel.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:10+00:00'
  input_hash: 3653edc015c461a8b89dbb2f5a9c0c905241d40a846efe0bc04748d6e67c41db
---

# Learning to Communicate

The article describes cooperative agents in a 2D environment learning a simple compositional language tied to perception and action via shared rewards. Training uses Gumbel-Softmax to approximate discrete messages, with speaking costs, a preference for compact vocabularies, and egocentric coordinate frames shaping interpretable symbols and compositional rules. The authors also show pointing and guiding behaviors when verbal communication is disallowed, and list connecting to human English as future work.

## Practical use

Offers concrete experimental ideas for grounding and emergent communication research, especially how reward and environment design change the structure of communication protocols.

## Evidence and limitations

Results come from carefully designed simple environments, and compositionality is not guaranteed to emerge. English word meanings are researchers' interpretations of abstract symbols, not evidence that the agents understand English or language generally.

[Source](https://openai.com/index/learning-to-communicate)

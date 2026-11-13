---
article_id: 8b7276cd935e31848cb5
source_content_hash: a620abccd187da5c148d79d451efa13b5d3e2d095e4757bcf853a5264489a603
source_summary_hash: 249853d6601367c4442ea746f339b43dd5560ff757224bfd87c8224bc81c31e7
generated_at: '2026-11-13T10:48:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We unknowingly gave particularly high rewards for metaphors with creatures.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: a8dd986cbacf56848f30c1d287a956eb26130df1b1343db1d106c89faf032837
---

# Where the goblins came from

OpenAI traced why GPT models frequently use metaphors like goblin and gremlin, finding that although the Nerdy personality appeared in only 2.5% of responses, it accounted for 66.7% of goblin mentions. Training audits showed reward preferences encouraging that personality favored outputs containing such words, and those expressions then entered later fine-tuning data; evidence suggested the style migrated to other contexts, and the team subsequently removed the relevant rewards, filtered training data, and added mitigation instructions in Codex.

## Practical use

A case study for debugging model linguistic habits: combine live behavior, conditionalized rewards, training lineage, and generated-data reuse chains to audit whether local optimization produces cross-context effects.

## Evidence and limitations

The article presents internal audits and training trends; cross-context migration is an evidence-supported interpretation, not a fully controlled ablation. The measures aimed to reduce the odd expressions and did not prove they were fully eliminated.

[Source](https://openai.com/index/where-the-goblins-came-from)

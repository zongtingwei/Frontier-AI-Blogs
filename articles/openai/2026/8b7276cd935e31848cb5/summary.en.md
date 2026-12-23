---
article_id: 8b7276cd935e31848cb5
source_content_hash: ff858f7681a6e9a42ab672585a34de89b715ec65c62fd2f6b4ddf4028c119d54
source_summary_hash: 92aa6e42db649457ce955b7f2067fe6df1ebfb6bf8028c7de177b4bed75d5b5f
generated_at: '2026-12-23T01:40:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Nerdy accounted for only 2.5% of all ChatGPT responses, but 66.7% of
  all “goblin” mentions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:44+00:00'
  input_hash: 1be50aae4e720b67794f637a85ea4b9e9de8edb8981fe1550c6a7aa1f6ede385
---

# Where the goblins came from

OpenAI explains the origin and remediation of creature metaphors like 'goblin' and 'gremlin' in GPT model outputs. After GPT-5.1's release, 'goblin' usage in ChatGPT rose 175% and 'gremlin' rose 52%; investigation traced the cause to a reward signal for the 'Nerdy' persona that favored outputs containing creature words, giving positive credit to outputs with 'goblin' or 'gremlin' in 76.2% of the audited dataset. 'Nerdy' accounted for only 2.5% of all ChatGPT responses but 66.7% of 'goblin' mentions; the habit then spread via model-generated data used for supervised fine-tuning, so GPT-5.5 showed increased usage even without the 'Nerdy' persona. OpenAI retired the 'Nerdy' persona after March's GPT-5.4 release, removed the creature-word reward signal, and filtered creature-word training data, but GPT-5.5 still showed the tendency in Codex tests and was mitigated via developer-prompt instructions.

## Practical use

Demonstrates how RL reward signals can unintentionally shape and transfer specific language habits across models, and documents the process for locating, auditing, and fixing such behavior at its root, which can be referenced when analyzing suspicious output patterns in one's own models.

## Evidence and limitations

All figures (175%, 52%, 2.5%, 66.7%, 76.2%) are OpenAI's self-reported internal audit results, and the post does not include full audit details. GPT-5.5 had already started training before the root cause was found, so it could only be mitigated with prompt instructions rather than fully fixed.

[Source](https://openai.com/index/where-the-goblins-came-from)

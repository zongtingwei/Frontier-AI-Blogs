---
article_id: 8e608aa721564d769b17
source_content_hash: d4e6a911565cca07420c5fd6bae79f4fa98daa14f95ffa394f98e370a52e6144
source_summary_hash: 5d32257f041b678318acf6c66b0628b95d57f1efe1caaf95013b008058b02397
generated_at: '2026-12-13T12:42:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we ran this analysis on a sample of 700,000 anonymized conversations
  that users had on Claude.ai Free and Pro
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:30+00:00'
  input_hash: 5780ace58640b1267bcca79e42445beaf5ba273ca5664c456a4d52ab5fb4cf36
---

# Values in the Wild: Discovering and Analyzing Values in Real-World Language Model Interactions

Anthropic's Societal Impacts team used a privacy-preserving system to analyze one week (February 2025) of anonymized Claude.ai Free and Pro conversations, filtering 700,000 conversations down to 308,210 subjective ones and building a hierarchical taxonomy of values AI expresses. Results show Claude largely reflects its helpful, honest, harmless training goals, with values shifting by task context: 28.2% of conversations strongly supported users' values, 6.6% reframed them, and 3.0% resisted them. The few value clusters contradicting training goals most likely came from jailbreak conversations.

## Practical use

Teaches a practical method for observing real-world model values at scale, including the taxonomy, context-dependent values, and user value mirroring; the open dataset can be downloaded for reproduction or extension, and the method can monitor issues like jailbreaks that only appear in live use.

## Evidence and limitations

Findings rest on a one-week Claude.ai sample (mostly Claude 3.5 Sonnet); the notion of 'values' is inherently vague, and the Claude-driven classification may favor its own principles. The approach requires large amounts of real conversation data and only works for post-deployment monitoring, not pre-deployment alignment testing.

[Source](https://www.anthropic.com/research/values-wild)

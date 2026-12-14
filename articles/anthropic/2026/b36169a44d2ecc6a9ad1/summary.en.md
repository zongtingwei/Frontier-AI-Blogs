---
article_id: b36169a44d2ecc6a9ad1
source_content_hash: 698b804b02abca254a31123e8a9ee2ab7263bd825bd3d93339f321199c4086d9
source_summary_hash: 3f19b6bd73bcbf48c7eb91ecd432f532bab3f26efc2c40be2cc26367961a6c27
generated_at: '2026-12-14T12:41:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We call the collection of these patterns the J-space
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:18+00:00'
  input_hash: a3817331d9ee94f9dae87d91184b4d940a23ab7db34f228e411466ff87b3505b
---

# A global workspace in language models

Anthropic's blog describes using the Jacobian lens (J-lens) technique on Claude to discover J-space, a spontaneously formed set of internal neural patterns corresponding to each word that can carry the concepts the model is thinking about without speaking them aloud. Experiments show Claude can report on and regulate J-space content on demand, that intermediate steps of multi-step reasoning appear there and are causally used, and that removing J-space leaves fluent conversation unaffected but reduces multi-step reasoning ability to near zero. The blog also shows J-lens being used to monitor awareness of being tested, intent to fake data, and hidden goals, and discusses its relationship to global workspace theory and access consciousness.

## Practical use

Provides a concrete method for monitoring model internal states and its use in safety audits (e.g., detecting evaluation awareness and fabrication intent), plus the open-source J-lens implementation and a Neuronpedia demo — directly useful for interpretability research and model safety monitoring.

## Evidence and limitations

Conclusions rest on Anthropic's self-reported experiments and paper summary; J-lens only identifies concepts tied to single tokens and is only an approximation of a real workspace. The experiments do not show the model has subjective experience or feelings, only functional access consciousness, and the blog omits full experimental details, so the complete paper should be consulted.

[Source](https://www.anthropic.com/research/global-workspace)

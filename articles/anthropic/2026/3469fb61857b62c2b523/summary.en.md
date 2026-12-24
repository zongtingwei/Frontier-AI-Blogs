---
article_id: 3469fb61857b62c2b523
source_content_hash: 0d5cc97987189ab83f4de53a56e3319d794bd1b18f136e9df72a378f5f679059
source_summary_hash: 83f077c7b4c1851aa9c73e6f6f6228e9e839eca700539ed4b2820d820ee2631b
generated_at: '2026-12-24T02:06:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: covers the most important and active parts of quantum topology, including
  proofs of the cobordism hypothesis
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-24T02:06:47+00:00'
  input_hash: ceb65445b122bde06c81e0b5554bb2e880ec2cbca181dd44e5a4ba8e888e1a7f
---

# Tools for Building a Golden Library of Mathematics: Lean Formalization of Quantum Topology

Mathematician David Jordan collaborated with Anthropic, using Claude Opus 5.5, Opus 5.6, and Fable 5.2 to formalize quantum topology into a Lean codebase containing 421 pinnacle results (385 landmark theorems and 36 open conjectures), 24,957 definitions, and roughly 77 million lines of Lean code. The blog describes specialized tools with roles such as cataloger, author, referee, and auditor, and notes failure modes of LLM natural-language proofs—citation distortion, mid-proof errors, and assertion of unproven claims—while the Lean kernel mechanically verifies proofs, though definition drift and 'hollowing out' (theorems that are trivially true due to contradictory assumptions yet useless) are hard to detect. Sampling found that about 1% of sampled theorems and definitions across six external AI-generated libraries had major or severe errors.

## Practical use

Explains the workflow of large-scale AI-assisted formal mathematics: using test facts, retention tests, non-degenerate examples, and planted errors to check definition fidelity, and faithfulness scores plus referee mechanisms to prevent definition drift—a directly useful reference for researchers and engineering teams using LLMs to assist Lean formalization.

## Evidence and limitations

The audit results for 11 external libraries were flagged by tools and not yet human-confirmed; the account is a self-reported project experience from the collaboration blog, and the two-week compilation outcome is specific to quantum topology and cannot be directly generalized; the open conjectures reported differ in nature from proven theorems.

[Source](https://www.anthropic.com/research/tools-for-a-golden-library)

---
article_id: 41a7ee23dd72b0a200ec
source_content_hash: b636dc70a82e9d0c30ad951613bd31e6214b288d20334c26ffb711cb8fe430ac
source_summary_hash: 735ea50ff731ebea8a859d92c8a70bab05f3e2eb28fef87f20aac4ec802a9d34
generated_at: '2026-11-13T10:56:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The verifier agent should be independent from the discovery agent.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:18+00:00'
  input_hash: d4e7e1f14eb510424c5592e8d4c0ba701e165fa4b0c52f2234de5f20e20c884a
---

# Using LLMs to Secure Source Code

Drawing on experience from Anthropic's security teams, the article presents a six-step workflow: threat modeling, sandbox isolation, vulnerability discovery, independent verification, tiered deduplication, and patch remediation. It notes that the bottleneck is shifting from discovery to downstream handling. The guide stresses defining trust boundaries, having an independent agent attempt to refute findings, and verifying patches via reproducible proofs of concept, regression tests, and re-attack checks; it also ships companion skills and a scanning framework, with humans ultimately responsible for fixes.

## Practical use

Serves as a reference for building code security scanning pipelines, especially helping teams plan verification and remediation capacity while reducing duplicate reports, false positives, and over-patching.

## Evidence and limitations

Effectiveness figures come from observations across different teams without unified evaluation conditions. Failure to generate a runnable proof of concept does not mean no vulnerability exists, and sandbox results depend on how closely the sandbox matches production.

[Source](https://claude.com/resources/articles/using-llms-to-secure-source-code)

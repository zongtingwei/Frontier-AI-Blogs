---
article_id: c45dc34214aef677936b
source_content_hash: bbf0035013d7fd44d0ac18722b2c1cd63e42dbbb0676b0636b0086025fe1cd67
source_summary_hash: 7a8739d22adabfe7f07cc27b0d8391469567e54f4c11fb0f0e36d649de5f6142
generated_at: '2026-11-13T10:49:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We insert beliefs into LLMs by finetuning them on synthetic documents.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: f9b97a8e044bf35fbc069a59be25614daa96001e6de9f5372fe8e2e7486c48d7
---

# Modifying LLM Beliefs with Synthetic Document Finetuning

The research introduces synthetic document finetuning (SDF): documents around a chosen proposition are generated, then used to finetune the model to act as if it believes the proposition across contexts, evaluated with behavioral tests and internal representation probes. Experiments implanted various false beliefs, though the least plausible propositions were harder to install stably; the authors also present simplified proofs of concept, including overwriting answers with false dangerous knowledge and inducing malicious behavior that leaves detectable traces.

## Practical use

Provides a method and open reproduction entry point for studying knowledge modification, forgetting, and misalignment detection, and shows how testing across contexts can distinguish surface compliance from more stable behavioral change.

## Evidence and limitations

Beliefs are defined behaviorally, not as confirmed subjective belief; the technique is not a deployment method, and inference or external information may restore true knowledge. The appendix reports some degraded safety metrics, and later corrections also reduced the claimed benefit of the document revision step to something more modest.

[Source](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf)

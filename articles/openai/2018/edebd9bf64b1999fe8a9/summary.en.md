---
article_id: edebd9bf64b1999fe8a9
source_content_hash: 7e0f13e248f5d786e5df975e56dc6a2ffe4b8a1250eaeb9611f7f8092780912b
source_summary_hash: 9b08692eb8ce9959b0de0046e56fa6b506315e222ee466088ec43b9857b6e7bf
generated_at: '2026-11-13T10:50:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In VALOR, the policy encodes contexts from a noise distribution into
  trajectories
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: da361cc24b905247f68f485f933d7bc98829b4e136daa0f830ef2456efdf88a7
---

# Variational Option Discovery Algorithms

The abstract proposes VALOR, linking variational option discovery to variational autoencoders: the policy encodes contexts sampled from a noise distribution into trajectories, and a decoder recovers the context from the full trajectory. The work also introduces a curriculum that gradually increases the number of contexts based on decoder performance, reported to stabilize training of VALOR and existing methods so a single agent learns more behavior modes than under a fixed context distribution. It also examines the method's limitations and downstream uses.

## Practical use

A research reference for unsupervised discovery of diverse behaviors, especially for thinking about controlling skill-learning difficulty via trajectory distinguishability and adaptive curricula.

## Evidence and limitations

Only the abstract is available, with no experimental environments, behavior-mode counts, or downstream results; the mention of examining downstream applicability does not mean the learned options have been shown to generally improve downstream tasks.

[Source](https://openai.com/index/variational-option-discovery-algorithms)

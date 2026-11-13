---
article_id: 96322b294d065cf6a4d9
source_content_hash: 4a596385d38bc061f989728067827768bf256b6a44e8f3d2ee22aaf692bc8fe5
source_summary_hash: 94871ae8d81cc11d43ae78ab1cb42c20c71ff1247510c42ff3e86414851b1f30
generated_at: '2026-11-13T10:56:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We tackle the second and third problem by introducing an adaptive scheme
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:10+00:00'
  input_hash: 0213f61350085f57c69a3a039359d3067db0d1345877242afc799a84bf0c4d06
---

# Better exploration with parameter noise

The article introduces adding adaptive noise to policy network parameters to produce exploration behavior that is more consistent over time while still observation-dependent. The method uses layer normalization to handle differing perturbation sensitivity across layers and adjusts noise scale based on magnitude of change in action space; according to OpenAI's reported results, after 20 epochs of HalfCheetah training the parameter-noise policy scored about 3,000 versus roughly 1,500 for traditional action noise. The article also notes that upon re-running experiments, DQN's separate policy output head proved unnecessary, simplifying the implementation.

## Practical use

Provides a comparable implementation approach for exploration mechanisms in reinforcement learning, and reminds researchers to verify through re-testing so as to eliminate unnecessary structures added because of earlier defects.

## Evidence and limitations

The performance results come from the listed Atari and MuJoCo experiments and cannot be assumed to generalize; cross-time consistency is the authors' explanation of the benefit mechanism, not a strict causal proof.

[Source](https://openai.com/index/better-exploration-with-parameter-noise)

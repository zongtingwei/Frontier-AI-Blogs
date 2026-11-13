---
article_id: 37fc52c0e256b7ecb389
source_content_hash: 005bf1d85698da0e3ac33ce3641a6fbfa10e721e73e80fa6964a6a3ca0bad71f
source_summary_hash: 46a7a42fdd4dcf3d08de4338e9a23205362c14bc8a4784bea6ffbcda02657c61
generated_at: '2026-11-13T10:52:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Role-playing as a child boosts activation of “I don’t know”
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 4f8d895a80190c72eabdc4f08318a87093df9d931cfc1ace3b27254424e1302d
---

# Circuits Updates - August 2025

Using a single attribution graph on Claude Haiku 3.5, the article examines how role prompting changes answers: when asked to role-play as a preschooler, the model says it doesn't know the square root of 27, whereas the default persona answers correctly. The authors propose a local circuit from the child concept to role-play to 'I don't know' and observe behavior changes via feature interventions; difficulty-related features also participate, and the model still answers the square root of 25 under the same role.

## Practical use

Offers a case study on how role prompting relates to knowledge expression, showing how to combine attribution graphs with activation interventions to distinguish between what the model knows and whether it reports an answer under a role setting.

## Evidence and limitations

This is a preliminary case on a single model with a few prompts; some interventions required large magnitudes, suggesting the circuit explanation is incomplete. It does not show that expert roles improve answer quality or establish a mechanism applicable to all roles.

[Source](https://transformer-circuits.pub/2025/august-update/index.html)

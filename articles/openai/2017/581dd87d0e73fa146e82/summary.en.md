---
article_id: 581dd87d0e73fa146e82
source_content_hash: 919c742047c0895b8119e64f7b31990f091e06ce51e18102bad179700a105588
source_summary_hash: a5006ee22fb726308c22d97c0e145df01a12190d6d5e46b4e955b18f9eeb2a9f
generated_at: '2026-11-13T10:56:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We dealt with this by pitting each agent against several different
  opponents rather than just one.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:27+00:00'
  input_hash: eaed7635193f9dab387f51b9724537a3a87af9f5e90dee7a46234c71447638e5
---

# Competitive Self-Play

The article describes agents learning complex soccer-like movements in a simulated 3D robot competition through self-play, with each agent trained independently using PPO. Rewards are phased from auxiliary tasks like standing and moving to match outcomes. Emergent behaviors include diving, dodging, feinting, and ball kicking and trapping, and a sumo policy kept its balance when transferred to unseen wind disturbances. To reduce overfitting to a single opponent, training used a diverse opponent pool combining parallel policies and historical policies.

## Practical use

Its approach—using competition to generate training difficulty, gradually removing auxiliary rewards, and mixing in historical opponents—can inform the design of multi-agent skill learning experiments.

## Evidence and limitations

The evidence comes mainly from specific simulated competitions and a single transfer example. Emergence of complex behaviors does not imply general physical competence, and generalization to arbitrary new opponents is not guaranteed.

[Source](https://openai.com/index/competitive-self-play)

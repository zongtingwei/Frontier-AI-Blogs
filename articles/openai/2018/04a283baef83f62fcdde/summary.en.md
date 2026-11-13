---
article_id: 04a283baef83f62fcdde
source_content_hash: 4ea88c94b18ee1334e1c38b703fe3b339e7c3328e1ff2e3f4c53cf9de412d87e
source_summary_hash: 916d9d4f72a37ebe6dc03a3cd79c292596ac2a217ad4630f05b2854137c50055
generated_at: '2026-11-13T10:50:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Therefore, we used a completely different test set for the final evaluation.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:53+00:00'
  input_hash: 25e1a10afb9cdd8092dcfd3bd120aa6dc11e0fcc4229e8f06edb0d581f664644
---

# Retro Contest: Results

The article announces results of the first Retro Contest: 923 teams registered and 229 submitted solutions, with leading methods coming mainly from tuning or extending PPO and Rainbow. To reduce overfitting to the public leaderboard, the final evaluation used 11 separate custom levels with three random seeds per level. Champion Dharmaraja scored 4,692 out of a theoretical maximum of 10,000; the top three used pretraining followed by fine-tuning or training from scratch, highlighting the importance of transfer learning and hyperparameter choices.

## Practical use

Useful as a reference for hidden test-set design in reinforcement learning competitions and for comparing practical improvements such as exploration bonuses, action spaces, network architectures, and fine-tuning learning rates.

## Evidence and limitations

Results are limited to the Sonic benchmark and its compute budget, and the finals evaluated only the latest submissions from the top ten on the public leaderboard. Multiple changes in the winning solutions cannot individually be treated as ablation-validated independent gains.

[Source](https://openai.com/index/retro-contest-results)

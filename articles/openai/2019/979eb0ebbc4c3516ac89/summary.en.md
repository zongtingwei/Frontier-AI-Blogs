---
article_id: 979eb0ebbc4c3516ac89
source_content_hash: 32bd058ca6302ecb722f70d2110b0530f571a2ccbad8143a0d3b394e33c987ef
source_summary_hash: 11c2a62ae6dd896f2e2c3f44c89404ae9488c60131ece043dcdfc05428e7b4fc
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: In words, we wish to minimize class loss while maximizing domain confusion.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 531442065df1674ea471859e946175f1f54f51b34e7d2d6fd977ee1303bdec78
---

# Third-Person Imitation Learning: Learning Policies from Different Viewpoints Through Domain Confusion

The report studies learning tasks from image demonstrations with different viewpoints or environmental appearances without teacher–student state correspondences, adding a shared feature extractor, behavior classifier, and domain classifier to generative adversarial imitation learning; reversing the domain-classification loss gradient encourages features that retain task information while suppressing domain differences, current and future frames jointly inform behavior classification, and the resulting signal drives TRPO policy updates. Experiments cover point-mass reaching, two-degree-of-freedom arm reaching, and inverted-pendulum balancing in MuJoCo, varying camera angle, target color, arm length, or pole color; learning curves averaged over five trials show reasonable policies on all three tasks, with ablations identifying domain confusion as essential and multiple-time-step inputs as modestly helpful, although third-person imitation remains weaker than first-person imitation and direct transfer of first-person policies fails markedly. Training is initially unstable, excessive domain-confusion weighting destroys task information while insufficient weighting leaves domain differences, no frame interval is optimal across tasks, and changing the pendulum task's viewpoint causes failure; the term unsupervised refers only to the absence of cross-domain state correspondences, since demonstrations still carry success/failure classes and domain labels.

## Practical use

The report provides a reproducible research reference for learning reward or cost functions from videos across viewpoints and for separating the contributions of visual domain differences, temporal information, and adversarial feature learning. Its ablations and failure cases help design baselines and tests of applicability for imitation learning across environments.

## Evidence and limitations

Evidence is limited to three simple simulated tasks, with no validation on real robots, human videos, or complex long-horizon manipulation. The method requires successful and failed demonstrations from the expert domain rather than fully unlabeled learning, and its sensitivity to viewpoint changes, domain-confusion weighting, and frame intervals prevents interpreting these limited experiments as reliable imitation from arbitrary viewpoints.

[Source](https://arxiv.org/pdf/1703.01703)

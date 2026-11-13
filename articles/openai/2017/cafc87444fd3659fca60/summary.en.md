---
article_id: cafc87444fd3659fca60
source_content_hash: 2ec7534c802f0f474305ce07c3c643f282e48271efff49c4239453d1b5b37cd6
source_summary_hash: 2451aa66262ba4c63743be25103d66e1fdbbb250d094d0c2db0575f122e44802
generated_at: '2026-11-13T10:54:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our approach is demonstrated on an object pushing task using a robotic
  arm.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 02d29477f448a893e2ab98f9b64b52a79a70580972d76954ccc3121dad7183b7
---

# Sim-to-Real Transfer of Robotic Control with Dynamics Randomization

Addressing the sim-to-real gap caused by imperfect simulator modeling, the abstract proposes randomizing simulator dynamics during training so policies adapt to varied dynamics, including conditions that visibly deviate from training. The approach is validated on a physical robotic arm in an object-pushing task: a policy trained only in simulation could still push objects from random initial configurations to target positions after deployment, with comparable performance. The authors also report robustness to large calibration errors.

## Practical use

Offers experimental ideas for reducing physical robot training needs, designing simulator dynamics perturbations, and testing transfer robustness.

## Evidence and limitations

Validation is limited to an arm-based object-pushing task. The abstract gives no success rates, error ranges, or randomization parameters, so results cannot be directly generalized to other robots or complex manipulation tasks.

[Source](https://openai.com/index/sim-to-real-transfer-of-robotic-control-with-dynamics-randomization)

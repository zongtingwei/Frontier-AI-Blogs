---
article_id: aa725438d590ef1e5657
source_content_hash: 400eb9492ede238cb01d06ca583533dbdcfe41ad6f91c61504e719e7882287c5
source_summary_hash: ec85c2cd60b5d0d85020539308198377e275c4a3e31b6939f66e581a412e1026
generated_at: '2026-12-18T01:59:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: adversarial examples can be printed out on standard paper then photographed
  with a standard smartphone, and still fool
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:31+00:00'
  input_hash: 78606f39e7a4683b715cac09dbe46f12c68c4a24b6f81168118339dce7206f7b
---

# Attacking machine learning with adversarial examples

This OpenAI blog explains adversarial examples: inputs deliberately crafted to make machine learning models err, such as a panda image perturbed so a classifier labels it a gibbon with high confidence. Citing research available at the time, it notes that adversarial examples can be printed on paper and photographed with a standard smartphone yet still fool classifiers, and can attack widely used reinforcement learning algorithms including DQN, TRPO, and A3C. It describes two then-current defenses (adversarial training and defensive distillation), and explains why gradient masking fails because attackers can train substitute models for transfer attacks.

## Practical use

Readers learn how adversarial attacks operate across image, physical, and RL settings, why weight decay and dropout are not effective defenses, and can use the open-source CleverHans library to test model vulnerability plus available implementations and tutorials for adversarial training.

## Evidence and limitations

Claims about attack effectiveness, printable attacks, and RL algorithm vulnerability cite published research from that time and reflect experimental-setting results. The blog states all tested defenses were non-adaptive and could be bypassed by stronger attackers, so conclusions on defense effectiveness apply only to the methods then available.

[Source](https://openai.com/index/attacking-machine-learning-with-adversarial-examples)

---
article_id: d52e32adb14790303dca
source_content_hash: 4b923d7c486e212b02a6ec46e973bfab84a74a7494d756a769423c33e078c103
source_summary_hash: eb178337ae60a84c754098cee38755298400bb4a5d2a9335557d2c2f774aacca
generated_at: '2026-11-16T11:05:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we seek ways to produce flexible and natural behaviours that can be
  reused and adapted to solve tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:40+00:00'
  input_hash: 4ef5e9f5a27f5dcc596443ea3b48a46a8c70e7c1337c6287ebbe8e6e8e51fe3a
---

# Producing flexible behaviours in simulated environments: three papers

The blog introduces three DeepMind papers on motor control of simulated bodies: the first shows complex behaviours such as jumping, turning, and crouching emerging from scratch in varied simulated bodies and terrains using only simple high-level objectives like moving forward without falling; the second uses adversarial imitation of motion capture to pre-learn human-like skills (walking, getting up, running) then repurpose them for tasks like climbing stairs; the third builds on generative models to imitate single demonstrated actions and produce novel behaviour transitions never seen in training.

## Practical use

Presents three concrete technical routes (emergence from objectives, adversarial imitation, generative behaviour modelling) for obtaining reusable motor skills with less manual engineering, useful as a methodological reference for physically simulated motor control research.

## Evidence and limitations

All results were obtained in physically simulated environments and do not involve real robots; the blog also notes that coordinating a greater range of behaviours in more complex situations is future work.

[Source](https://deepmind.google/blog/producing-flexible-behaviours-in-simulated-environments)

---
article_id: 740d039f34215d949d80
source_content_hash: 76bdc9416e2eabe99d7d59bc9d3d50b7ab95be2043ed9c73d2e7a60bac239514
source_summary_hash: de9bfde2168e751eabd03fb519a6d6c941917ef8b2466e9196c9fb2ffacdd9c3
generated_at: '2026-11-13T10:51:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We also demonstrate an 80% success rate on real-world grasp attempts
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:06+00:00'
  input_hash: 429d5b4dbba18d0646312e5d0cb9efff778d35191e253c927a6f810e36406c74
---

# Domain randomization and generative models for robotic grasping

The abstract applies domain randomization to object synthesis, training a grasp planning network on millions of procedurally generated, unrealistic-looking unique objects. Because one object may admit multiple successful grasps, the study proposes an autoregressive model that maps scene sensor input to a probability distribution over grasp actions. The authors report that after training only on randomized simulation objects, the system exceeded 90% success in simulation tests on unseen realistic objects and achieved an 80% success rate on physical grasp attempts.

## Practical use

It offers a data-generation approach to compensate for limited training object variety, and demonstrates representing multiple feasible grasps with a probability distribution.

## Evidence and limitations

The simulation and physical success rates correspond to different test conditions; the abstract does not give attempt counts, object composition, or uncertainty, so these figures should not be read as general success rates on arbitrary objects.

[Source](https://openai.com/index/domain-randomization-and-generative-models-for-robotic-grasping)

---
article_id: 0d962cb696d54b20f8f9
source_content_hash: 758e557446daaf9a003d106e3a5085946c04842f287bd63ae315d9ef43e04e19
source_summary_hash: 0557ad17ca8adf7936fa96df7bacaef67261761fc82693f3cdb42de19d008da4
generated_at: '2026-11-16T11:06:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it ends up with a policy that is often better than the individual policies
  used to create it
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:23+00:00'
  input_hash: 95afc93989b2e97a5130a4f2d681458abb3c3465eeaf3e86d77b36dee2f664f4
---

# Fast reinforcement learning through the composition of behaviours

The blog introduces the generalised policy evaluation (GPE) and generalised policy improvement (GPI) framework published in PNAS: based on successor features, an agent stores multiple feature statistics per policy (e.g., coffee quality, distance), can immediately evaluate known policies under any preference combination, and can "stitch together" policies to create new ones often better than any individual known policy. In a 10x10 grid object-collection experiment, a GPE-GPI agent that learned only two policies (seek coffee, seek food) solved new tasks such as "seek coffee while avoiding food" without further training, using far less data than a model-free Q-learning agent.

## Practical use

Offers RL researchers a middle ground between model-free and model-based approaches for transfer learning, useful for fast adaptation to new preference/reward settings, and maps the research lineage of successor features and behaviour composition.

## Evidence and limitations

Main experiments used a simple grid environment, with prior papers covering 3D first-person environments and quadruped navigation; GPI performance depends on the coverage of known policies and is not guaranteed optimal; the blog notes the neuroscience evidence that humans follow a similar principle is preliminary.

[Source](https://deepmind.google/blog/fast-reinforcement-learning-through-the-composition-of-behaviours)

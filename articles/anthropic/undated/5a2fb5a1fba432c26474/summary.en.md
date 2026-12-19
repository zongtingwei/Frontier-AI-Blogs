---
article_id: 5a2fb5a1fba432c26474
source_content_hash: 4f420e0e85caad58171e2e7869be684cc17bde8a0db675291ee746fa4334946d
source_summary_hash: 8eed2c71e807136ba4e3d1fb8d0ea76860e0993f5874bec08de2826fa0cad1f0
generated_at: '2026-12-19T06:37:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Ultra can correctly complete {person_name} was born in the year 1
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:47+00:00'
  input_hash: 7fca310316b98415615648a69950a47d9951e3fc420b2420043e291fa8b42d52
---

# How Many Neurons Does a Model Use to Store Someone's Birth Year?

The blog studies how birth years are stored in Nemotron 3 Ultra, a 550B-parameter mixture-of-experts model, which correctly completes the birth year of 768,474 people (out of 1.8 million Wikipedia individuals, restricted to those born within the millennium; correctness means the joint probability of the last three digits exceeds 50%). Results show that years of famous people can be stored in layers L34-42 by few or even single highly interpretable neurons (for the most famous people, after ablating tens of thousands of active neurons, adding back a single neuron restored about 80% of the damage in roughly half of cases), while years of obscure people are distributed across the outputs of dozens to hundreds of neurons that jointly focus on the correct year through constructive interference, with no single neuron interpretable or necessary. The authors hypothesize the model uses surface features like nationality and name spelling to hash each person onto different neurons in multiple ways, storing more facts with limited neurons; this pattern also appears in other tested models.

## Practical use

Helps understand how distributed information storage coexists with single-neuron interpretability in large models: it offers a behavior-driven method for finding neurons in interpretability research and cautions against inferring from a few clean-neuron examples that most model information is localized and interpretable; facts about obscure people cannot be reasoned about from neuron text descriptions alone.

## Evidence and limitations

Conclusions are based on birth years as a specific fact type, on the tested models, and on people born within the millennium who have Wikipedia pages; 'correct completion' is defined as joint probability of the last three digits exceeding 50%. Single-neuron recovery examples are anecdotal, with the authors explicitly warning against over-relying on a single enticing example, and the explanatory mechanism (such as the hashing hypothesis) remains speculative and not fully verified.

[Source](https://transformer-circuits.pub/2026/birthyears/index.html)

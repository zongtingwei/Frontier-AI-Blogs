---
article_id: e4ccd46451d8f5ccd063
source_content_hash: 15dc963ef51b84d42fd9116ca11c72d6d1efa852331f2f23a45e9aa000c6e662
source_summary_hash: 49e94c0924761686d8ace039a25709f9c11759441a7a9339475c45ca3e2ec45f
generated_at: '2026-11-13T10:56:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: By collecting hundreds of thousands of examples of neurons interacting
  and visualizing those
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: b371216f340806cf9167005836c021cd61c42fd9fe17156c3e0a1fa26cbd7bc2
---

# Introducing Activation Atlases

OpenAI and Google researchers jointly developed activation atlases, which extend feature visualization beyond individual neurons to the space of joint representations by aggregating large numbers of neuron interaction examples. Using this tool, they found spurious correlations in image classification: the model used noodles as a cue for woks, and adding noodles to an image corner made it misclassify with 45% probability in the described experiment. This demonstrates the potential of interpretability tools to locate model weaknesses.

## Practical use

Offers a concrete approach for auditing vision models: examine joint features first, then propose testable failure mechanisms, and verify with image modifications whether the model relies on irrelevant cues.

## Evidence and limitations

Results come from the specific visual model and attack experiment described in the article, and the attack success rate cannot be generalized to other models. The analogy to fairness issues is structural only, not a validated bias-detection capability.

[Source](https://openai.com/index/introducing-activation-atlases)

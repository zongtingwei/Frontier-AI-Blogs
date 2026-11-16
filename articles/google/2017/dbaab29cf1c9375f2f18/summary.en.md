---
article_id: dbaab29cf1c9375f2f18
source_content_hash: 2a693e6b916b7063808c2af060d0b57e93dc766fdacebe9f4e5e290eb92fdce8
source_summary_hash: e721ac8a99aeb77ea861bc01c7bbf2ab901f10768d537148b014e0a7afa54a7e
generated_at: '2026-11-16T11:05:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: SCAN learns both the visual primitives and conceptual abstractions
  primarily from unsupervised observations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:40+00:00'
  input_hash: 35a254bcd9507875bd05b93f327a5fefdac83d6ba3b77fad5224ccc5acad7b31
---

# SCAN: creating new visual concepts by recombining familiar ones

The blog introduces the Symbol-Concept Association Network (SCAN) from a DeepMind paper, a neural network component that learns a grounded visual concept hierarchy. SCAN first learns interpretable visual primitives (colour, shape, position, etc.) from observation in a simulated DeepMind Lab 3D world, then learns concepts and recombination operators (such as 'and' and 'ignore') from a few image-word pairs, after which it can imagine never-seen novel concepts from language instructions alone, such as blue apples. Officially, each concept required as few as five image-label pairs.

## Practical use

Demonstrates a concrete method for learning compositional visual concepts with minimal supervision, useful as a reference for research on compositionality, few-shot concept learning, and vision-language association.

## Evidence and limitations

Training and demonstrations took place in the constrained DeepMind Lab simulation with a few objects (hats, suitcases, ice lollies), so the concept range is limited; the results are a research demonstration of the time and do not imply generalisation to open-world real visual concepts.

[Source](https://deepmind.google/blog/imagine-this-creating-new-visual-concepts-by-recombining-familiar-ones)

# SCAN: creating new visual concepts by recombining familiar ones

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-12

The blog introduces the Symbol-Concept Association Network (SCAN) from a DeepMind paper, a neural network component that learns a grounded visual concept hierarchy. SCAN first learns interpretable visual primitives (colour, shape, position, etc.) from observation in a simulated DeepMind Lab 3D world, then learns concepts and recombination operators (such as 'and' and 'ignore') from a few image-word pairs, after which it can imagine never-seen novel concepts from language instructions alone, such as blue apples. Officially, each concept required as few as five image-label pairs.

## Practical use

Demonstrates a concrete method for learning compositional visual concepts with minimal supervision, useful as a reference for research on compositionality, few-shot concept learning, and vision-language association.

## Evidence and limitations

Training and demonstrations took place in the constrained DeepMind Lab simulation with a few objects (hats, suitcases, ice lollies), so the concept range is limited; the results are a research demonstration of the time and do not imply generalisation to open-world real visual concepts.

[Source](https://deepmind.google/blog/imagine-this-creating-new-visual-concepts-by-recombining-familiar-ones)

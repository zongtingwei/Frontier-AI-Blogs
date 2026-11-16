# Understanding Deep Learning Through Neuron Deletion

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-03-21

Inspired by neuroscience lesion experiments, the study deletes individual neurons and groups of neurons in image-classification networks and measures the resulting performance changes. Highly selective, easily interpreted neurons such as "cat neurons" were no more important than neurons with difficult-to-interpret activity, while networks that generalized to unseen images were more resilient to deletion than networks that merely memorized training images. The authors propose this robustness measurement as a way to help identify undesirable memorization and advocate studying all neurons rather than only interpretable ones.

## Practical use

The method offers a direct performance-intervention approach to network interpretability and generalization analysis beyond inspecting individual selective neurons.

## Evidence and limitations

The findings come from the reported image-classification experiments. Resistance to deletion neither guarantees generalization nor makes a network unbreakable, and the conclusions should not be extended unconditionally to every architecture or task.

[Source](https://deepmind.google/blog/understanding-deep-learning-through-neuron-deletion)

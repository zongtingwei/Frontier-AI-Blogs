# A Generalist Agent (Gato)

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-05-12

This DeepMind blog post introduces Gato, a generalist agent where a single network with the same weights serves as a multi-modal, multi-task, multi-embodiment generalist policy that can play Atari games, caption images, chat, stack blocks with a real robot arm, and more, deciding from context whether to output text, joint torques, button presses, or other tokens. During training, data from different tasks and modalities are serialized into a flat token sequence and processed by a transformer similar to a large language model, with loss computed only on action and text targets; at deployment the model autoregressively samples actions token by token within a 1024-token context window.

## Practical use

Shows how language-model-style serialization can extend to cross-modal, cross-embodiment control, useful as a reference for generalist agent training and deployment pipelines; the task-coverage statistics give a sense of the model's capability range.

## Evidence and limitations

This is a brief introduction page without complete per-task performance figures or method details; the mentioned performance is the count of tasks where the pretrained model exceeds a percentage of expert score; specific numbers require the associated paper; no systematic discussion of model limitations is included.

[Source](https://deepmind.google/blog/a-generalist-agent)

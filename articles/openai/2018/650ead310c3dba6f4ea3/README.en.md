# Learning complex goals with iterated amplification

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-10-22

The article proposes iterated amplification: when complex tasks cannot be directly evaluated, training signals are built layer by layer from task decomposition and solutions to smaller tasks, after which a system is trained to directly solve larger tasks. The envisioned scheme requires humans to decompose tasks and complete minimal subtasks, but the experiments at the time actually used algorithmic supervision, achieving performance close to direct supervised learning on five toy algorithmic tasks, without yet incorporating real human feedback.

## Practical use

Provides an approach to constructing supervision for goals that are hard to label or evaluate directly, useful for analyzing the relationships among task decomposition, composition of sub-solutions, and layer-by-layer learning.

## Evidence and limitations

Evidence is limited to five simple algorithmic tasks; real human participation and complex tasks beyond human ability remain untested. Scalable alignment capability is a research vision that rests on assumptions such as decomposability.

[Source](https://openai.com/index/learning-complex-goals-with-iterated-amplification)

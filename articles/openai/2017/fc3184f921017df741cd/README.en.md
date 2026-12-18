# Learning to Communicate

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-03-16

OpenAI framed language emergence as a cooperative multi-agent reinforcement learning problem: agents in a 2D world coordinate via environmental actions and broadcast word-like symbols, using Gumbel-Softmax to approximate discrete communication decisions, with a differentiable channel during training that hardens into discrete outputs afterward. The blog reports that the resulting language shows grounded and compositional features, and describes three corrective measures: a cost per utterance, rewards for frequently used words proportional to usage frequency, and an egocentric coordinate system. Agents also collaborate through pointing, guiding, or pushing when textual communication is unavailable.

## Practical use

Explains experimental design details of multi-agent language emergence, including the cooperative reward mechanism and differentiable communication channel, plus concrete methods (utterance cost, word preference, coordinate setup) for steering language toward interpretable, compositional forms.

## Evidence and limitations

The blog itself notes the language is very simple, covering only basic nouns, verbs, and commands like 'Go to'; some policies depend on the specific environment and could break if the world's geography changes. Whether the language scales with environmental complexity remains future work, and the link to human language is a hypothesis, not a verified conclusion.

[Source](https://openai.com/index/learning-to-communicate)

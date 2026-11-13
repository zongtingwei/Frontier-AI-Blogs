# Hindsight Experience Replay

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-05

This abstract proposes Hindsight Experience Replay (HER) to improve learning efficiency under sparse binary rewards, reduce the need for complex reward design, and combine with arbitrary off-policy RL algorithms. The study uses only task-completion as reward across three robotic arm tasks—pushing, sliding objects, and pick-and-place; ablations show HER is a key component for training in these environments. The authors also report that policies trained in simulation could be deployed on a physical robot and complete the tasks.

## Practical use

Provides a method reference for sparse-reward learning in goal-directed robotic tasks, and demonstrates an approach of combining ablation experiments with real-robot transfer to verify a method's role.

## Evidence and limitations

The page contains only the abstract, without details on experience relabeling or success rates, sample sizes, or the scale of physical testing, so benefits and generalization cannot be quantified from it.

[Source](https://openai.com/index/hindsight-experience-replay)

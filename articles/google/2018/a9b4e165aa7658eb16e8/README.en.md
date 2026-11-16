# Scalable agent architecture for distributed training: IMPALA and V-trace with DMLab-30

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-02-05

The blog announces DMLab-30, a set of 30 diverse tasks built on the open-source DeepMind Lab environment with unified visual and action spaces, and the Importance Weighted Actor-Learner Architecture for multi-task training. The architecture fully decouples acting and learning: actors only collect experience while one or more central learners compute gradients, with a new off-policy correction called V-trace compensating for policy lag. According to the official report, it processes one-to-two orders of magnitude more experience than similar agents, is 10 times more data efficient than distributed A3C on DMLab-30 with double the final score, and throughput scales almost linearly with the number of actors and learners.

## Practical use

Explains the design of large-scale distributed RL (decoupled actor-learner, off-policy correction) with concrete throughput and data-efficiency figures; DMLab-30 can serve as a benchmark for multi-task RL research.

## Evidence and limitations

Efficiency and score figures come from DeepMind's own report and are limited to comparisons in the described environments such as DMLab-30; software availability reflects the time of publication and is not guaranteed today.

[Source](https://deepmind.google/blog/scalable-agent-architecture-for-distributed-training)

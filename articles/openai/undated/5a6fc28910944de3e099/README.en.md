# Policy Representation Learning and Generalization in Multiagent Systems

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/34af51d1579f3a7c309e9ec55813e298f06b0d47c5ecb91acb3425418e8817c4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report proposes an encoder–decoder framework that learns representations of black-box agents' policies from a few interaction episodes: a multilayer perceptron encodes observation–action pairs and averages them into an episode embedding, which conditions behavioral cloning of the same agent's actions in another episode, while a triplet loss brings representations of the same agent closer and separates different agents. An agent interaction graph distinguishes weak generalization to new interactions among known agents from strong generalization to unseen agents, evaluated through clustering, outcome prediction, and reinforcement learning in competitive RoboSumo and cooperative communication in ParticleWorld; in RoboSumo, the combined objective achieved within-class/between-class distance ratios of 0.22 and 0.21 for weak and strong generalization and weak-generalization prediction accuracy of 0.73, while pure imitation achieved the best strong-generalization prediction accuracy of 0.60. Opponent embeddings improved policy performance against held-out opponents, with the combined objective performing best overall, and combined embeddings raised ParticleWorld's mean test reward from −18.99 to −17.20; however, no method learned an effective speaker against all 28 listeners, so the experiment used the 14 listeners with the best pretraining performance, limiting the supported generalization gains to the tested simulations and selection procedure.

## Practical use

The framework offers a research reference for reusing interaction trajectories to build policy embeddings for behavioral clustering, interaction-outcome prediction, and conditional policy training. Interaction-graph splits help distinguish generalization to new interactions from generalization to new agents.

## Evidence and limitations

Evidence comes from two simulated environments, with RoboSumo restricted to quadruped robots and no validation in real settings, interactions involving more than two agents at once, or history-dependent policies. The best objective varies by task, the combined objective does not lead on every metric, policy training requires access to other agents' interaction data, and RoboSumo's stronger offline than online embeddings suggest sensitivity to changing interaction distributions.

[Source](https://arxiv.org/pdf/1806.06464)

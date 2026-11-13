# Learning to Explore through Meta-Reinforcement Learning: Sampling Distributions and Post-Adaptation Returns

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/6a66c1fbe96a296a84de272971cf35089686210dd1ce283f75a16a77c7f8d2e1.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report frames meta-reinforcement learning as learning to quickly obtain effective sampling distributions in new environments and proposes E-MAML, whose meta-gradient accounts for how initial trajectory sampling affects post-update returns; a second method, E-RL², retains exploration-stage information in the recurrent network's forward pass but excludes immediate exploration rewards from training-return calculations, evaluating early behavior through later gains. Experiments use Krazy World, with variable tile meanings and dynamics, and 20×20 mazes, evaluating on 32 training environments and 64 held-out test environments and averaging 64 repetitions of the complete experiment; at test time, gradient-based methods perform one policy update, while recurrent methods undergo three exploration episodes before evaluation on subsequent episodes. In Krazy World, E-MAML converges faster than MAML but reaches similar final performance, while E-RL² achieves the best final performance with higher early variance; recurrent methods perform better overall in mazes, and heuristic measures of tile coverage, repeated hazard encounters, and goal attainment support improved environment identification, although whether the extra gradient term actually corresponds to stronger exploration remains an open question.

## Practical use

The derivation helps researchers check whether meta-reinforcement-learning objectives omit sampling dependencies. The evaluation shows how pre- and post-adaptation returns, state coverage, and environment-identification measures can assess rapid adaptation beyond final reward alone.

## Evidence and limitations

Evidence is limited to two types of synthetic environments and does not establish transfer to real control tasks. Algorithms use different adaptation mechanisms and test-episode schedules, exploration metrics are heuristic proxies, and E-RL² is an extension inspired by E-MAML rather than an equally rigorous derivation.

[Source](https://arxiv.org/pdf/1803.01118)

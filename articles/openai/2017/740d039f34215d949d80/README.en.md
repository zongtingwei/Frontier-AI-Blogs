# Domain randomization and generative models for robotic grasping

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-10-17

The abstract applies domain randomization to object synthesis, training a grasp planning network on millions of procedurally generated, unrealistic-looking unique objects. Because one object may admit multiple successful grasps, the study proposes an autoregressive model that maps scene sensor input to a probability distribution over grasp actions. The authors report that after training only on randomized simulation objects, the system exceeded 90% success in simulation tests on unseen realistic objects and achieved an 80% success rate on physical grasp attempts.

## Practical use

It offers a data-generation approach to compensate for limited training object variety, and demonstrates representing multiple feasible grasps with a probability distribution.

## Evidence and limitations

The simulation and physical success rates correspond to different test conditions; the abstract does not give attempt counts, object composition, or uncertainty, so these figures should not be read as general success rates on arbitrary objects.

[Source](https://openai.com/index/domain-randomization-and-generative-models-for-robotic-grasping)

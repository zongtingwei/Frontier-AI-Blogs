# Competitive Self-Play: Simulated Robots Emerge Movement Skills

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-10-11

The blog describes training multiple 3D robots in the MuJoCo simulation environment on adversarial games like sumo, chase, and soccer. Each agent is trained independently with Proximal Policy Optimization, and the reward is annealed from a dense auxiliary reward down to zero, scoring only by win/loss. Agents thereby emerge skills such as tackling, ducking, faking, kicking, catching, and diving without hand-designed environments; the blog also reported transfer learning (standing under unseen wind disturbances) and a method against overfitting: having agents play against ensembles of parallel-trained opponents plus earlier policies.

## Practical use

Shows how self-play with simple objectives and competitive pressure can yield complex behaviors, and demonstrates the practical use of diverse opponent ensembles to reduce overfitting to specific opponents. The blog open-sourced the MuJoCo environments and trained policies for reproducing the experiments.

## Evidence and limitations

Results are from simulated MuJoCo environments and simple adversarial tasks—an experimental report of the time, with no real robots or clinical validation. The complexity of agent behavior remains constrained by the task setup.

[Source](https://openai.com/index/competitive-self-play)

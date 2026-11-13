# Asymmetric Actor-Critic: Training Visual Robot Policies with Full Simulation State

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/e807f73e6ef36adf219025a5dd5ec292f54a05032cbb86ba7faba39bb6cbed6a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-10-18

The report proposes an asymmetric actor-critic in which the critic receives the full simulation state, goal state, and action during training, while the policy receives only current and goal images and requires no full state at deployment; the implementation builds on DDPG, combines hindsight experience replay for sparse rewards with an auxiliary bottleneck layer that predicts the full state to improve training efficiency. Comparisons of symmetric inputs, asymmetric inputs, and DAgger imitation learning in Particle, Reacher, and Fetch Pick simulations report better final performance for the asymmetric method, faster initial learning but earlier saturation for imitation learning, and improved learning speed or stability with the bottleneck, with curves showing variation across five random seeds. With texture, lighting, camera, and depth randomization, simulation-only training produced policies that succeeded in all five real Fetch-arm trials for each of three tasks—picking, forward pushing, and moving a block—whereas all three tasks failed when all randomization was removed; however, the small real-world sample and preprocessing such as depth-hole filling and recoloring parts of the robot prevent direct generalization to arbitrary objects or scenes.

## Practical use

The work provides an experimental-design reference for visual robot learning that uses full state available during training for value estimation and combines it with replay for sparse rewards. Randomization ablations help identify conditions important for simulation-to-real transfer.

## Evidence and limitations

Each real-world task was tested only five times, while simulated Fetch Pick fixes gripper rotation and starts half of training episodes with the block already grasped. Real-world evaluation uses a specific arm, camera, and block, mainly with simulated goal images, and does not establish reliability in complex open environments.

[Source](https://arxiv.org/pdf/1710.06542)

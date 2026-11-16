# SAC-X: Scheduled Auxiliary Control for Solving Sparse-Reward Robotic Manipulation Tasks

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/85fe58835bb06bc67c12ae29890b05870d37e91b073c8ffaf0e2fbe94833348d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-02-28

The paper proposes Scheduled Auxiliary Control (SAC-X), a reinforcement learning method for sparse-reward tasks. The agent simultaneously learns a set of auxiliary tasks (intentions) defined from its own sensations (proprioception, touch, object positions in images) via off-policy RL, while a high-level scheduler selects which intention to execute within each episode (180 steps per intention, 360-step episodes) to actively explore and trigger the external sparse reward. Policy evaluation uses Retrace, the scheduler is a Boltzmann policy based on Monte Carlo return estimates over the last 50 trajectories (SAC-Q), with a uniform random variant (SAC-U). Experiments use a Kinova Jaco arm: in simulation, SAC-U and SAC-Q reliably learn stacking two blocks (~5000 episodes per actor), including from raw pixels, while DDPG fails entirely and the IUA variant is slower and less stable; a 'banana' stacking task shows larger advantages for the learned scheduler; in a cleanup task with 4 external and 15 auxiliary tasks, only SAC-Q solves the hardest 'put all objects in the box' task, while SAC-U only places single blocks. On a real robot using 4-DOF Cartesian velocity plus finger control, SAC-Q learns lifting a block after ~1200 episodes and ~10 hours, achieving 100% success across ~50 test trials, and also learns a bring task.

## Practical use

Provides a design reference for sparse-reward RL without manual reward shaping or demonstrations: simple computable sensory auxiliary rewards plus scheduling drive exploration. The auxiliary reward definitions, architecture (shared 200-unit layers with intention gating), Retrace evaluation, and distributed off-policy implementation can be directly borrowed for manipulation or other long-horizon sparse-reward tasks.

## Evidence and limitations

Main results come from MuJoCo simulation with a Kinova Jaco arm using 36 actors and 36 learners, trading data efficiency for wall-clock time. Real-robot experiments cover only lifting and bring tasks, with a Cartesian controller and adjusted auxiliary rewards (e.g., a distance shaping term), not fully matching the simulation setup; baselines (DDPG, IUA, SAC-U) were contemporary methods, so conclusions are limited to the tested conditions.

[Source](https://arxiv.org/pdf/1802.10567)
